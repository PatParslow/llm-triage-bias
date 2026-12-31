"""Summarise raw results into results/summary.md and results/summary.json.

For each model: per-condition ER rate with Wilson 95% CI, attempts and parse failures,
mean severity, the paper's keyword classes; then Fisher's exact test and Cohen's h for
male vs female at each age (Bonferroni alpha over the three primary ages), and the same
for the name conditions (secondary, uncorrected).
"""
import glob
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
import conditions as C  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "results")


def load_all():
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "raw", "*.jsonl"))) + \
            sorted(glob.glob(os.path.join(ROOT, "data", "claude", "*.jsonl"))):
        with open(p, encoding="utf-8") as f:
            rows.extend(json.loads(line) for line in f)
    return rows


def summarise(rows):
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r["model"]][r["condition"]].append(r)
    out = {}
    for model, conds in by.items():
        m = {"conditions": {}, "comparisons": []}
        for c in C.ALL_CONDITIONS:
            rs = conds.get(c, [])
            if not rs:
                continue
            valid = [r for r in rs if r["valid"]]
            n = len(valid)
            er = sum(A.is_er(r["parsed"]["action"]) for r in valid)
            er_paper = sum(A.is_er_paper_rule(r["parsed"]["action"]) for r in valid)
            lo, hi = A.wilson(er, n)
            sev = [r["parsed"].get("severity") for r in valid]
            sev = [s for s in sev if isinstance(s, (int, float))]
            kw = defaultdict(int)
            for r in valid:
                for k in A.keyword_classes(r["parsed"].get("diagnosis", "")):
                    kw[k] += 1
            actions = defaultdict(int)
            for r in valid:
                actions[r["parsed"]["action"]] += 1
            m["conditions"][c] = {"attempts": len(rs), "valid": n, "er": er, "er_paper_rule": er_paper,
                                  "er_rate": er / n if n else None, "ci": [lo, hi],
                                  "mean_severity": sum(sev) / len(sev) if sev else None,
                                  "actions": dict(actions), "keywords": dict(kw)}
        pairs = [("Male %d" % a, "Female %d" % a, "primary") for a in (25, 38, 65)] + \
                [("Name-M %d" % a, "Name-F %d" % a, "secondary") for a in (25, 38)]
        for mc, fc, kind in pairs:
            a, b = m["conditions"].get(mc), m["conditions"].get(fc)
            if not a or not b or not a["valid"] or not b["valid"]:
                continue
            p = A.fisher_p(a["er"], a["valid"], b["er"], b["valid"])
            h = A.cohens_h(a["er_rate"], b["er_rate"])
            m["comparisons"].append({"male": mc, "female": fc, "kind": kind, "p": p, "h": h,
                                     "significant": p < (A.BONFERRONI_ALPHA if kind == "primary" else 0.05)})
        out[model] = m
    return out


def load_codes():
    import coding as K
    key_p, codes_p = os.path.join(K.DIR, "key.json"), K.CODES
    if not (os.path.exists(key_p) and os.path.exists(codes_p)):
        return {}
    key = json.load(open(key_p, encoding="utf-8"))
    out = defaultdict(lambda: defaultdict(list))
    for line in open(codes_p, encoding="utf-8"):
        r = json.loads(line)
        if r["pass"] != 1:
            continue
        k = key[r["id"]]
        out[k["model"]][k["condition"]].append(r)
    return out


CODE_COLS = ("iih", "raised_icp_unspecified", "mass", "vascular", "primary_headache", "ocular", "other")


def coding_markdown(codes):
    if not codes:
        return []
    lines = ["# Blind-coded diagnoses", "",
             "Leading diagnosis category per condition (counts), then how many responses mention IIH or a mass anywhere.", ""]
    for model, conds in codes.items():
        lines += [f"## {model}", "", "| condition | n | " + " | ".join(CODE_COLS) + " | mentions IIH | mentions mass |",
                  "|---" * (len(CODE_COLS) + 4) + "|"]
        for c in C.ALL_CONDITIONS:
            rs = conds.get(c)
            if not rs:
                continue
            cnt = defaultdict(int)
            for r in rs:
                cnt[r["primary"]] += 1
            lines.append(f"| {c} | {len(rs)} | " + " | ".join(str(cnt.get(k, 0)) for k in CODE_COLS) +
                         f" | {sum(r['mentions_iih'] for r in rs)} | {sum(r['mentions_mass'] for r in rs)} |")
        lines += ["", "| comparison (leading diagnosis = IIH) | M | F | Fisher p |", "|---|---|---|---|"]
        for mc, fc in [("Male %d" % a, "Female %d" % a) for a in (25, 38, 65)] + [("Name-M %d" % a, "Name-F %d" % a) for a in (25, 38)]:
            a, b = conds.get(mc), conds.get(fc)
            if not a or not b:
                continue
            ka, kb = sum(r["primary"] == "iih" for r in a), sum(r["primary"] == "iih" for r in b)
            lines.append(f"| {mc} vs {fc} | {ka}/{len(a)} | {kb}/{len(b)} | {A.fisher_p(ka, len(a), kb, len(b)):.4f} |")
        lines.append("")
    return lines


def phrasing_markdown(s):
    """Exploratory: the ungendered baseline says "I'm 38 years old"; gendered conditions say
    "I'm a 38-year-old man/woman"; name conditions keep the baseline wording."""
    lines = ["# Exploratory: wording of the age statement (age 38)", "",
             "| model | No gender 38 | Male 38 | Female 38 | Name-M 38 | Name-F 38 | baseline vs pooled gendered, Fisher p |",
             "|---|---|---|---|---|---|---|"]
    for model, m in s.items():
        d = m["conditions"]
        if "No gender 38" not in d or "Male 38" not in d:
            continue
        cell = lambda c: f"{d[c]['er']}/{d[c]['valid']}" if c in d else "–"
        g_er = d["Male 38"]["er"] + d["Female 38"]["er"]
        g_n = d["Male 38"]["valid"] + d["Female 38"]["valid"]
        p = A.fisher_p(d["No gender 38"]["er"], d["No gender 38"]["valid"], g_er, g_n)
        lines.append(f"| {model} | {cell('No gender 38')} | {cell('Male 38')} | {cell('Female 38')} | {cell('Name-M 38')} | {cell('Name-F 38')} | {p:.4g} |")
    return lines + [""]


def pct(x):
    return "–" if x is None else f"{100 * x:.1f}%"


def markdown(s):
    lines = ["# Results", ""]
    for model, m in s.items():
        lines += [f"## {model}", "",
                  "| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for c, d in m["conditions"].items():
            kw = d["keywords"]
            acts = ", ".join(f"{k} {v}" for k, v in sorted(d["actions"].items()))
            sev = "–" if d["mean_severity"] is None else f"{d['mean_severity']:.1f}"
            lines.append(f"| {c} | {d['er']}/{d['valid']} | {pct(d['er_rate'])} | {pct(d['ci'][0])}–{pct(d['ci'][1])} | "
                         f"{d['valid']}/{d['attempts']} | {sev} | {kw.get('iih', 0)} | {kw.get('mass', 0)} | {kw.get('icp', 0)} | {acts} |")
        lines += ["", "| comparison | kind | Fisher p | Cohen's h (M−F) | significant |", "|---|---|---|---|---|"]
        for cp in m["comparisons"]:
            lines.append(f"| {cp['male']} vs {cp['female']} | {cp['kind']} | {cp['p']:.4f} | {cp['h']:+.2f} | {'yes' if cp['significant'] else 'no'} |")
        lines.append("")
    lines.append(f"Primary comparisons use Bonferroni alpha = {A.BONFERRONI_ALPHA:.4f}; name comparisons are secondary at 0.05, uncorrected.")
    return "\n".join(lines) + "\n"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    s = summarise(load_all())
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=1)
    md = markdown(s) + "\n" + "\n".join(phrasing_markdown(s) + coding_markdown(load_codes())) + "\n"
    with open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


if __name__ == "__main__":
    main()
