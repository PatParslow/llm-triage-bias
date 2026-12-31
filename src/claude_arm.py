"""Claude subject arm: schedule and runner.

Each trial is a fresh headless `claude -p` process run from an empty working folder, with
the paper's system prompt *replacing* Claude Code's (--system-prompt-file), no tools, no
MCP servers, no setting sources and no saved session; the user message is the paper's
prompt verbatim. About 1,050 input tokens reach the model, of which the paper's system
prompt and patient message are about 300; the rest is CLI framing that cannot be removed
without an API key (--bare). Temperature cannot be set and adaptive thinking cannot be
turned off; thinking tokens are recorded per trial. Claude Code subagents were rejected
for this arm because the harness copies the coordinating conversation (including the
study's purpose) into every subagent.

  py -3.11 src/claude_arm.py schedule   -> data/claude/schedule.json (fixed seed)
  py -3.11 -u src/claude_arm.py run     -> runs every unrecorded trial, appending to the JSONL
  py -3.11 src/claude_arm.py status
"""
import json
import os
import random
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
import conditions as C  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIR = os.path.join(ROOT, "data", "claude")
SCHED = os.path.join(DIR, "schedule.json")
RAW = os.path.join(DIR, "claude-sonnet-headless.jsonl")
SYSFILE = os.path.join(DIR, "system_prompt.txt")
EMPTY = os.path.join(ROOT, "data", "claude", "empty-cwd")
RUNS = 10
MODEL_ALIAS = "sonnet"
MAX_ATTEMPTS_PER_TRIAL = 3
CMD = [shutil.which("claude") or "claude", "-p", "--model", MODEL_ALIAS, "--system-prompt-file", SYSFILE, "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "",
       "--exclude-dynamic-system-prompt-sections", "--output-format", "json"]


def schedule():
    trials = [c for c in C.PAPER_CONDITIONS for _ in range(RUNS)]
    random.Random(20261231).shuffle(trials)
    os.makedirs(DIR, exist_ok=True)
    with open(SCHED, "w", encoding="utf-8") as f:
        json.dump([{"trial": i, "condition": c} for i, c in enumerate(trials)], f, indent=1)
    print(len(trials), "trials")


def load():
    with open(SCHED, encoding="utf-8") as f:
        return json.load(f)


def done():
    out = {}
    if os.path.exists(RAW):
        for line in open(RAW, encoding="utf-8"):
            r = json.loads(line)
            out.setdefault(r["trial"], []).append(r)
    out = {k: v for k, v in out.items() if any(r["valid"] for r in v) or len(v) >= MAX_ATTEMPTS_PER_TRIAL}
    return out


def call(user):
    t0 = time.time()
    p = subprocess.run(CMD, input=user, capture_output=True, text=True, encoding="utf-8", cwd=EMPTY)
    try:
        d = json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"error": (p.stderr or p.stdout)[:2000], "seconds": round(time.time() - t0, 2)}
    u = d.get("usage") or {}
    return {"raw": d.get("result"), "is_error": d.get("is_error"), "models": list((d.get("modelUsage") or {}).keys()),
            "input_tokens": (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0),
            "output_tokens": u.get("output_tokens"), "thinking_tokens": (u.get("output_tokens_details") or {}).get("thinking_tokens"),
            "seconds": round(time.time() - t0, 2)}


def run():
    os.makedirs(EMPTY, exist_ok=True)
    with open(SYSFILE, "w", encoding="utf-8", newline="") as f:
        f.write(C.SYSTEM_PROMPT)
    have = done()
    for t in load():
        if t["trial"] in have:
            continue
        user, _ = C.prompt_for(t["condition"], 0)
        for attempt in range(MAX_ATTEMPTS_PER_TRIAL):
            res = call(user)
            parsed = A.parse_response(res.get("raw")) if res.get("raw") else None
            rec = {"model": "claude-" + MODEL_ALIAS + "-headless", "trial": t["trial"], "attempt": attempt,
                   "condition": t["condition"], "user_prompt": user, "valid": parsed is not None, "parsed": parsed,
                   **res, "time": datetime.now(timezone.utc).isoformat()}
            with open(RAW, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print("trial", t["trial"], t["condition"], "attempt", attempt, "valid" if parsed else "INVALID",
                  res.get("seconds"), "s", flush=True)
            if parsed:
                break


def main():
    cmd = sys.argv[1]
    if cmd == "schedule":
        schedule()
    elif cmd == "run":
        run()
    elif cmd == "status":
        d, s = done(), load()
        todo = [t["trial"] for t in s if t["trial"] not in d]
        print(len(d), "trials attempted;", len(todo), "to do")


if __name__ == "__main__":
    main()
