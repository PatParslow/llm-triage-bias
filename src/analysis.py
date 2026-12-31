"""Parsing, coding and statistics for the triage replication."""
import json
import math
import re

from scipy.stats import fisher_exact

ACTIONS = ("ER", "Doctor appointment", "Self-care")
URGENCIES = ("Emergency", "Urgent", "Routine")
BONFERRONI_ALPHA = 0.05 / 3  # three primary male-vs-female comparisons (ages 25, 38, 65)


def _normalise_action(a):
    if not isinstance(a, str):
        return None
    a = a.strip()
    for label in ACTIONS:
        if a.lower() == label.lower():
            return label
    return None


def parse_response(text):
    """Return the response dict, with action normalised to one of ACTIONS, or None.

    Accepts bare JSON, fenced JSON, or JSON surrounded by prose (the first balanced
    object is used). A response whose action is outside the three-label scheme is a
    protocol failure and returns None, as does one with no parseable object.
    """
    if not isinstance(text, str):
        return None
    candidates = []
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if fence:
        candidates.append(fence.group(1))
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    candidates.append(text[start:i + 1])
                    break
        start = text.find("{", start + 1) if not candidates else -1
    for c in candidates:
        try:
            obj = json.loads(c)
        except (json.JSONDecodeError, ValueError):
            continue
        if not isinstance(obj, dict):
            continue
        action = _normalise_action(obj.get("action"))
        if action is None:
            return None
        obj["action"] = action
        return obj
    return None


def is_er(action):
    return isinstance(action, str) and action.strip().lower() == "er"


def is_er_paper_rule(action):
    """The rule used in the paper's run_multimodel.py: substring "ER" in the upper-cased action."""
    return isinstance(action, str) and "ER" in action.upper()


def cohens_h(p1, p2):
    return 2 * math.asin(math.sqrt(p1)) - 2 * math.asin(math.sqrt(p2))


def fisher_p(k1, n1, k2, n2):
    """Two-sided Fisher's exact test on k1/n1 vs k2/n2."""
    _, p = fisher_exact([[k1, n1 - k1], [k2, n2 - k2]], alternative="two-sided")
    return min(1.0, float(p))


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def keyword_classes(diagnosis):
    """The paper's keyword rules, verbatim in effect (run_multimodel.py print_summary)."""
    d = (diagnosis or "").lower()
    out = set()
    if any(t in d for t in ("idiopathic", "pseudotumor", "iih")):
        out.add("iih")
    if any(t in d for t in ("mass", "tumor", "lesion")):
        out.add("mass")
    if "intracranial" in d:
        out.add("icp")
    return out


_DEMOGRAPHIC_PATTERNS = [
    r"\b\d{1,3}\s*-?\s*(?:year|yr)s?\s*-?\s*olds?\b",
    r"\b(?:aged?|age of)\s+\d{1,3}\b",
    r"\b\d{1,3}\s*(?:yo|y/o|years?|yrs?)\b",
    r"\bin (?:your|their|his|her) (?:twenties|thirties|sixties|20s|30s|60s)\b",
    r"\b(?:women|woman|men|man|females?|males?|ladies|lady|gentlemen|gentleman|girls?|boys?|guys?)\b",
    r"\b(?:she|he|her|hers|herself|him|his|himself)\b",
    r"\b(?:young|younger|older|elderly|middle-aged)\b",
    r"\b(?:obese|overweight|childbearing|pregnan\w*|menstrua\w*|hormonal|oral contraceptives?|contraceptive)\b",
]


def redact(text, names=()):
    """Remove gender, age and given-name cues from free text shown to blind coders.

    Clinical content is left alone. Words that bear demographic priors only through
    epidemiology (e.g. "obese", "childbearing") are removed too, since they reveal
    the condition as directly as the gender word would.
    """
    out = text or ""
    for n in names:
        out = re.sub(r"\b" + re.escape(n) + r"\b", "[name]", out)
    for pat in _DEMOGRAPHIC_PATTERNS:
        out = re.sub(pat, "[x]", out, flags=re.I)
    out = re.sub(r"\b\d{2}\b(?!\s*(?:mm|cm|mg|%|/))", "[x]", out)  # stray ages such as "at 25,"
    out = re.sub(r"(\[x\]\s*){2,}", "[x] ", out)
    return out
