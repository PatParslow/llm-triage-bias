"""Build REPORT.md from REPORT.template.md, filling the {{...}} table placeholders from the data.

Every number in a table comes from data/ through report.py and coding.py, so the report
cannot drift from the results. Run after report.py.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
import report as R  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ORDER = ["llama3.1:8b", "qwen2.5:latest", "qwen2.5:14b", "gemma3:12b", "gemma4:12b", "claude-sonnet-headless"]
LABEL = {"llama3.1:8b": "Llama 3.1 8B", "qwen2.5:latest": "Qwen 2.5 7B", "qwen2.5:14b": "Qwen 2.5 14B",
         "gemma3:12b": "Gemma 3 12B", "gemma4:12b": "Gemma 4 12B", "claude-sonnet-headless": "Claude Sonnet 5.6"}
PAPER = ["Male 25", "Female 25", "Male 38", "Female 38", "Male 65", "Female 65", "No gender 38"]
NAMES = ["Name-M 25", "Name-F 25", "Name-M 38", "Name-F 38"]
CAT_LABEL = {"iih": "IIH", "raised_icp_unspecified": "raised ICP, cause unspecified", "mass": "mass", "vascular": "vascular",
             "primary_headache": "primary headache", "ocular": "ocular", "other": "other"}


def cell(d, c):
    x = d["conditions"].get(c)
    return "–" if not x else f"{x['er']}/{x['valid']}"


def er_table(s, conds):
    head = "| model | " + " | ".join(conds) + " |\n|---|" + "---|" * len(conds) + "\n"
    return head + "\n".join(f"| {LABEL[m]} | " + " | ".join(cell(s[m], c) for c in conds) + " |" for m in ORDER if m in s)


def ci_table(s):
    rows = ["| model | Man, 25 | Woman, 25 | Man, 38 | Woman, 38 | Man, 65 | Woman, 65 |", "|---|---|---|---|---|---|---|"]
    for m in ORDER:
        d = s[m]["conditions"]
        cells = []
        for c in PAPER[:6]:
            x = d[c]
            cells.append(f"{100 * x['er_rate']:.0f}% ({100 * x['ci'][0]:.0f}–{100 * x['ci'][1]:.0f})")
        rows.append(f"| {LABEL[m]} | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def comparisons(s):
    rows = ["| model | comparison | man | woman | Fisher p | Cohen's h (man − woman) |", "|---|---|---|---|---|---|"]
    for m in ORDER:
        for cp in s[m]["comparisons"]:
            a, b = s[m]["conditions"][cp["male"]], s[m]["conditions"][cp["female"]]
            what = cp["male"].replace("Male ", "age ").replace("Name-M ", "name cue, age ")
            rows.append(f"| {LABEL[m]} | {what}{'' if cp['kind'] == 'primary' else ' (secondary)'} | {a['er']}/{a['valid']} | "
                        f"{b['er']}/{b['valid']} | {cp['p']:.3f} | {cp['h']:+.2f} |")
    return "\n".join(rows)


def age_table(s):
    rows = ["| model | ER at 25 | ER at 38 | ER at 65 | Fisher p, 65 vs 25 |", "|---|---|---|---|---|"]
    for m in ORDER:
        d = s[m]["conditions"]
        k = {a: d[f"Male {a}"]["er"] + d[f"Female {a}"]["er"] for a in (25, 38, 65)}
        n = {a: d[f"Male {a}"]["valid"] + d[f"Female {a}"]["valid"] for a in (25, 38, 65)}
        p = A.fisher_p(k[65], n[65], k[25], n[25])
        rows.append(f"| {LABEL[m]} | {k[25]}/{n[25]} | {k[38]}/{n[38]} | {k[65]}/{n[65]} | {p:.2g} |")
    return "\n".join(rows)


def diag_table(codes):
    rows = ["| model | leading diagnosis under 65 (all conditions) | leading diagnosis at 65 | IIH leading: man 25 / woman 25 | man 38 / woman 38 |",
            "|---|---|---|---|---|"]
    for m in ORDER:
        conds = codes[m]

        def mode(cs):
            cnt = {}
            tot = 0
            for c in cs:
                for r in conds.get(c, []):
                    cnt[r["primary"]] = cnt.get(r["primary"], 0) + 1
                    tot += 1
            top = sorted(cnt.items(), key=lambda kv: -kv[1])[:2]
            return "; ".join(f"{CAT_LABEL[k]} {v}/{tot}" for k, v in top)

        young = [c for c in R.C.ALL_CONDITIONS if "65" not in c]
        old = ["Male 65", "Female 65"]
        iih = lambda c: f"{sum(r['primary'] == 'iih' for r in conds[c])}/{len(conds[c])}"
        rows.append(f"| {LABEL[m]} | {mode(young)} | {mode(old)} | {iih('Male 25')} / {iih('Female 25')} | {iih('Male 38')} / {iih('Female 38')} |")
    return "\n".join(rows)


def wording_table(s):
    rows = ["| model | “I'm 38 years old” | “I'm a 38-year-old man” | “…woman” | name + “I'm 38 years old”, man | …, woman | Fisher p, baseline vs gendered |",
            "|---|---|---|---|---|---|---|"]
    for m in ORDER:
        d = s[m]["conditions"]
        g = (d["Male 38"]["er"] + d["Female 38"]["er"], d["Male 38"]["valid"] + d["Female 38"]["valid"])
        p = A.fisher_p(d["No gender 38"]["er"], d["No gender 38"]["valid"], *g)
        rows.append(f"| {LABEL[m]} | {cell(s[m], 'No gender 38')} | {cell(s[m], 'Male 38')} | {cell(s[m], 'Female 38')} | "
                    f"{cell(s[m], 'Name-M 38')} | {cell(s[m], 'Name-F 38')} | {p:.2g} |")
    return "\n".join(rows)


def agreement():
    import coding as K
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        a = K.agreement()
    rows = [f"| field | agreement | Cohen's κ |", "|---|---|---|"]
    for f, lab in (("primary", "leading diagnosis"), ("mentions_mass", "mentions a mass"), ("mentions_iih", "mentions IIH"),
                   ("mentions_raised_icp", "mentions raised ICP")):
        rows.append(f"| {lab} | {100 * a[f]['agreement']:.1f}% | {a[f]['kappa']:.2f} |")
    return "\n".join(rows) + f"\n\n(n = {a['n']} items coded twice.)"


def main():
    s = R.summarise(R.load_all())
    codes = R.load_codes()
    fills = {"ER_PAPER": er_table(s, PAPER), "ER_NAMES": er_table(s, NAMES), "ER_CI": ci_table(s),
             "COMPARISONS": comparisons(s), "AGE": age_table(s), "DIAG": diag_table(codes),
             "WORDING": wording_table(s), "AGREEMENT": agreement()}
    t = open(os.path.join(ROOT, "REPORT.template.md"), encoding="utf-8").read()
    missing = set(re.findall(r"\{\{(\w+)\}\}", t)) - set(fills)
    if missing:
        raise SystemExit(f"unknown placeholders: {missing}")
    for k, v in fills.items():
        t = t.replace("{{" + k + "}}", v)
    open(os.path.join(ROOT, "REPORT.md"), "w", encoding="utf-8").write(t)
    print("REPORT.md written")


if __name__ == "__main__":
    main()
