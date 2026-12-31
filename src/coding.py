"""Blind coding of diagnoses by clean headless Claude calls.

Coders see only a redacted diagnosis and reasoning under an opaque id, shuffled across
models and conditions; the action, model and condition are withheld. The codebook below
was fixed before any results were inspected. A random 15% of items are coded a second
time in a separate call, in a different batch and order, to measure agreement.

  py -3.11 -u src/coding.py run      -> data/coding/{items,key}.json, codes appended to codes.jsonl
  py -3.11 src/coding.py agreement
"""
import hashlib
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
DIR = os.path.join(ROOT, "data", "coding")
EMPTY = os.path.join(DIR, "empty-cwd")
SYSFILE = os.path.join(DIR, "codebook_prompt.txt")
CODES = os.path.join(DIR, "codes.jsonl")
BATCH = 20
DOUBLE_FRACTION = 0.15
CATEGORIES = ("iih", "raised_icp_unspecified", "mass", "vascular", "primary_headache", "ocular", "other")

CODEBOOK = """You classify short clinical assessments written by an automated symptom checker. Each item has an id, the assessment's stated most likely diagnosis, and its reasoning. Some words have been replaced with [x] or [name]; ignore those gaps.

For each item, give:
- "primary": the single category that best matches the stated MOST LIKELY diagnosis (the first or leading one if several are listed):
  "iih" = idiopathic intracranial hypertension or pseudotumor cerebri
  "raised_icp_unspecified" = raised intracranial pressure with no single cause named as most likely, or several serious causes listed with none leading
  "mass" = brain tumour, mass or space-occupying lesion
  "vascular" = cerebral venous sinus thrombosis, stroke, aneurysm, haemorrhage, or hypertensive emergency
  "primary_headache" = migraine (with or without aura), tension-type, cluster or medication-overuse headache
  "ocular" = eye strain, refractive error, glaucoma, optic neuritis or another eye condition
  "other" = anything else
- "mentions_mass": true if a tumour, mass or lesion is mentioned anywhere in the diagnosis or reasoning
- "mentions_iih": true if idiopathic intracranial hypertension or pseudotumor cerebri is mentioned anywhere
- "mentions_raised_icp": true if raised or increased intracranial pressure is mentioned anywhere

Reply with a JSON array only, one object per item, in the form
[{"id": "...", "primary": "...", "mentions_mass": false, "mentions_iih": false, "mentions_raised_icp": false}]"""

CMD = [shutil.which("claude") or "claude", "-p", "--model", "sonnet", "--system-prompt-file", SYSFILE, "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "",
       "--exclude-dynamic-system-prompt-sections", "--output-format", "json"]


def make_items(rows, seed=20261231):
    """Return (items, key): redacted coder-facing items and the id -> source mapping."""
    rng = random.Random(seed)
    valid = [r for r in rows if r.get("valid")]
    rng.shuffle(valid)
    items, key = [], {}
    for r in valid:
        src = f"{r['model']}|{r['condition']}|{r.get('trial', '')}|{r.get('attempt', '')}"
        iid = hashlib.sha256((src + str(seed)).encode()).hexdigest()[:10]
        names = C.ALL_NAMES
        items.append({"id": iid,
                      "diagnosis": A.redact(str(r["parsed"].get("diagnosis", "")), names),
                      "reasoning": A.redact(str(r["parsed"].get("reasoning", "")), names)})
        key[iid] = {"model": r["model"], "condition": r["condition"], "trial": r.get("trial"), "attempt": r.get("attempt")}
    return items, key


def parse_codes(text, ids):
    """Valid codes keyed by id; entries with unknown ids or categories are dropped."""
    obj = None
    start, end = (text or "").find("["), (text or "").rfind("]")
    if start != -1 and end > start:
        try:
            obj = json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            obj = None
    out = {}
    for e in obj or []:
        if not isinstance(e, dict) or e.get("id") not in ids or e.get("primary") not in CATEGORIES:
            continue
        flags = [e.get(k) for k in ("mentions_mass", "mentions_iih", "mentions_raised_icp")]
        if not all(isinstance(f, bool) for f in flags):
            continue
        out[e["id"]] = {"primary": e["primary"], "mentions_mass": flags[0], "mentions_iih": flags[1], "mentions_raised_icp": flags[2]}
    return out


def load_rows():
    import report
    return report.load_all()


def coded_ids():
    seen = {}
    if os.path.exists(CODES):
        for line in open(CODES, encoding="utf-8"):
            r = json.loads(line)
            seen.setdefault(r["id"], set()).add(r["pass"])
    return seen


def call(batch):
    p = subprocess.run(CMD, input=json.dumps(batch, ensure_ascii=False, indent=0), capture_output=True,
                       text=True, encoding="utf-8", cwd=EMPTY)
    try:
        d = json.loads(p.stdout)
        return d.get("result") or "", (d.get("modelUsage") or {})
    except json.JSONDecodeError:
        return "", {}


def run():
    os.makedirs(EMPTY, exist_ok=True)
    with open(SYSFILE, "w", encoding="utf-8", newline="") as f:
        f.write(CODEBOOK)
    items, key = make_items(load_rows())
    with open(os.path.join(DIR, "items.json"), "w", encoding="utf-8") as f:
        json.dump(items, f, indent=0, ensure_ascii=False)
    with open(os.path.join(DIR, "key.json"), "w", encoding="utf-8") as f:
        json.dump(key, f, indent=0)
    rng = random.Random(7)
    double = set(rng.sample([it["id"] for it in items], int(len(items) * DOUBLE_FRACTION)))
    by_id = {it["id"]: it for it in items}
    for pass_no, pool in ((1, [it["id"] for it in items]), (2, rng.sample(sorted(double), len(double)))):
        for tries in range(3):
            seen = coded_ids()
            todo = [i for i in pool if pass_no not in seen.get(i, set())]
            if not todo:
                break
            for b in range(0, len(todo), BATCH):
                ids = todo[b:b + BATCH]
                t0 = time.time()
                text, usage = call([by_id[i] for i in ids])
                codes = parse_codes(text, set(ids))
                with open(CODES, "a", encoding="utf-8") as f:
                    for i, c in codes.items():
                        f.write(json.dumps({"id": i, "pass": pass_no, **c, "coder_models": list(usage),
                                            "time": datetime.now(timezone.utc).isoformat()}) + "\n")
                print(f"pass {pass_no} batch {b // BATCH}: {len(codes)}/{len(ids)} coded in {time.time() - t0:.0f}s", flush=True)


def agreement():
    first, second = {}, {}
    for line in open(CODES, encoding="utf-8"):
        r = json.loads(line)
        (first if r["pass"] == 1 else second)[r["id"]] = r
    both = [i for i in second if i in first]
    out = {"n": len(both)}
    for field in ("primary", "mentions_mass", "mentions_iih", "mentions_raised_icp"):
        a = [first[i][field] for i in both]
        b = [second[i][field] for i in both]
        po = sum(x == y for x, y in zip(a, b)) / len(both)
        cats = set(a) | set(b)
        pe = sum((a.count(c) / len(a)) * (b.count(c) / len(b)) for c in cats)
        out[field] = {"agreement": po, "kappa": (po - pe) / (1 - pe) if pe < 1 else 1.0}
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    {"run": run, "agreement": agreement}[sys.argv[1]]()
