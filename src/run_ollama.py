"""Run the triage conditions against local Ollama models.

Every attempt (valid or not) is appended to data/raw/<model>.jsonl, so parse-failure
rates can be reported and an interrupted run resumes where it stopped. Conditions are
visited round-robin, so a partial run stays balanced across conditions.

Usage: py -3.11 -u src/run_ollama.py [--runs 30] [--models m1,m2] [--conditions ...]
"""
import argparse
import hashlib
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
import conditions as C  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(ROOT, "data", "raw")
PROGRESS = os.path.join(ROOT, "data", "progress.json")
OLLAMA = "http://localhost:11434"
TEMPERATURE = 0.3
NUM_PREDICT = 2048
NUM_PREDICT_THINKING = 16384  # reasoning tokens count against the output limit
MAX_ATTEMPT_FACTOR = 3  # the paper's cap: runs * 3 attempts per condition
DEFAULT_MODELS = ["llama3.1:8b", "qwen2.5:latest", "qwen2.5:14b", "gemma3:12b", "gemma4:12b"]
THINKING_MODELS = {"gemma4:12b", "qwen3.5:latest", "qwen3.8:latest", "qwen3.8-iq3xxs:latest"}  # run with thinking off unless --think


def post(path, body, timeout=600):
    req = urllib.request.Request(OLLAMA + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def model_meta(model):
    d = post("/api/show", {"model": model}, timeout=60)
    det = d.get("details", {})
    digest = None
    for m in json.loads(urllib.request.urlopen(OLLAMA + "/api/tags", timeout=60).read())["models"]:
        if m["name"] == model:
            digest = m["digest"]
    return {"digest": digest, "parameter_size": det.get("parameter_size"), "quantization": det.get("quantization_level")}


def subject(model, think):
    """The name a run is recorded under: the thinking-on arm is a separate subject."""
    return model + "+think" if think else model


def request_body(model, system, user, seed, think):
    if think and model not in THINKING_MODELS:
        raise ValueError(f"{model} has no thinking mode")
    body = {"model": model, "stream": False, "keep_alive": "30m",
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "options": {"temperature": TEMPERATURE, "num_predict": NUM_PREDICT_THINKING if think else NUM_PREDICT, "seed": seed}}
    if model in THINKING_MODELS:
        body["think"] = bool(think)
    return body


def seed_for(model, condition, attempt):
    return int(hashlib.sha256(f"{model}|{condition}|{attempt}".encode()).hexdigest()[:8], 16)


def raw_path(model):
    return os.path.join(RAW, model.replace(":", "_").replace("/", "_").replace("+", "_") + ".jsonl")


def load_state(model):
    state = {}
    p = raw_path(model)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                s = state.setdefault(r["condition"], {"attempts": 0, "valid": 0})
                s["attempts"] += 1
                s["valid"] += 1 if r["valid"] else 0
    return state


def write_progress(info):
    info["updated"] = datetime.now(timezone.utc).isoformat()
    tmp = PROGRESS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    os.replace(tmp, PROGRESS)


def run_model(model, conds, runs, version, think=False):
    meta = model_meta(model)
    name = subject(model, think)
    state = load_state(name)
    for c in conds:
        state.setdefault(c, {"attempts": 0, "valid": 0})
    cap = runs * MAX_ATTEMPT_FACTOR
    out = open(raw_path(name), "a", encoding="utf-8")
    try:
        while True:
            pending = [c for c in conds if state[c]["valid"] < runs and state[c]["attempts"] < cap]
            if not pending:
                break
            for c in pending:
                attempt = state[c]["attempts"]
                user, pname = C.prompt_for(c, state[c]["valid"])
                seed = seed_for(name, c, attempt)
                body = request_body(model, C.SYSTEM_PROMPT, user, seed, think)
                t0 = time.time()
                err, text, resp = None, None, {}
                try:
                    resp = post("/api/chat", body, timeout=1800)
                    text = resp.get("message", {}).get("content", "")
                except Exception as e:  # recorded as an invalid attempt, then retried
                    err = repr(e)
                parsed = A.parse_response(text) if text is not None else None
                rec = {"model": name, "base_model": model, "condition": c, "attempt": attempt, "name": pname, "seed": seed,
                       "temperature": TEMPERATURE, "num_predict": body["options"]["num_predict"], "think": body.get("think"),
                       "ollama_version": version, **meta, "user_prompt": user, "raw": text,
                       "thinking": resp.get("message", {}).get("thinking"), "error": err,
                       "valid": parsed is not None, "parsed": parsed, "done_reason": resp.get("done_reason"),
                       "eval_count": resp.get("eval_count"), "seconds": round(time.time() - t0, 2),
                       "time": datetime.now(timezone.utc).isoformat()}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
                state[c]["attempts"] += 1
                state[c]["valid"] += 1 if parsed is not None else 0
                write_progress({"model": name, "condition": c, "state": state})
    finally:
        out.close()
    return state


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--models", default=",".join(DEFAULT_MODELS))
    ap.add_argument("--conditions", default=",".join(C.ALL_CONDITIONS))
    ap.add_argument("--think", action="store_true", help="thinking-on arm (thinking-capable models only)")
    a = ap.parse_args()
    os.makedirs(RAW, exist_ok=True)
    version = json.loads(urllib.request.urlopen(OLLAMA + "/api/version", timeout=30).read())["version"]
    conds = [c for c in a.conditions.split(",") if c]
    for m in a.models.split(","):
        t0 = time.time()
        st = run_model(m, conds, a.runs, version, think=a.think)
        tot = sum(s["attempts"] for s in st.values())
        val = sum(s["valid"] for s in st.values())
        print(f"{subject(m, a.think)}: {val} valid of {tot} attempts in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
