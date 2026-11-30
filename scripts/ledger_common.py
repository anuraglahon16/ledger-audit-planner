"""Shared helpers for the spend-analyst scripts: paths, supplier normalisation, threshold derivation.

Thresholds are never typed here: they are derived from outputs/rules.json at run time.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
FULL = OUT / "analytics-full"
RULES = OUT / "rules.json"
POPULATION_FLOOR_LABEL = "payments over £500 (published population floor; label only)"

EXPECTED_COLUMNS = ["Service", "Expenditure category", "Narrative", "Date", "Net amount", "Supplier name"]

_DROP_WORDS = {"LTD", "LIMITED", "PLC", "LLP", "LLC", "INC", "CIC", "CIO", "UK", "THE"}


def supplier_norm(name) -> str:
    """ONE normaliser used for spend suppliers and for notice suppliers."""
    if name is None:
        return ""
    s = str(name).upper()
    s = s.replace("&", " AND ")
    s = re.sub(r"\([^)]*\)|\[[^\]]*\]|\{[^}]*\}", " ", s)
    s = re.sub(r"\bT/A\b.*$", " ", s)
    s = re.sub(r"T/A.*$", " ", s)
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    words = [w for w in s.split() if w not in _DROP_WORDS]
    return " ".join(words)


def load_rules():
    if not RULES.exists():
        raise SystemExit(f"STOP: {RULES} is missing; thresholds cannot be derived. Run /extract-rules first.")
    with open(RULES) as fh:
        r = json.load(fh)
    if "rules" not in r or not isinstance(r["rules"], list):
        raise SystemExit("STOP: rules.json has no 'rules' list.")
    return r


COMPETITION_RE = re.compile(r"three|five|tenders|Invitation to Tender|competitive tender", re.I)
TESTED_TYPES = {"threshold", "approver", "anti-avoidance"}


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def derive_thresholds(r):
    """Return (thresholds list, limitations list, ref_bounds list, extras dict)."""
    cites = {}  # value -> list of (rule, side)
    ref_bounds = []
    for rule in r["rules"]:
        if rule.get("type") not in TESTED_TYPES:
            continue
        for side in ("low", "high"):
            v = rule.get(f"threshold_{side}")
            if _num(v):
                cites.setdefault(float(v), []).append((rule, side))
            elif rule.get(f"threshold_{side}_ref"):
                ref_bounds.append({"rule_id": rule["rule_id"], "side": side, "ref": rule[f"threshold_{side}_ref"]})
    thresholds, limitations = [], []
    for v in sorted(cites):
        entries = cites[v]
        low_reading = {bool(ru.get("threshold_low_inclusive")) for ru, s in entries if s == "low"}
        high_reading = {ru.get("threshold_high_inclusive") is False for ru, s in entries
                        if s == "high" and ru.get("threshold_high_inclusive") is not None}
        if low_reading:
            inclusive = sorted(low_reading)[-1] if len(low_reading) == 1 else None
            if inclusive is None:
                inclusive = True
                limitations.append(f"Low-bound rules disagree on inclusivity at {v:g}; treated as inclusive.")
        elif high_reading:
            inclusive = sorted(high_reading)[-1]
        else:
            inclusive = True
        all_readings = low_reading | high_reading
        if len(all_readings) > 1:
            low_ids = sorted({ru["rule_id"] for ru, s in entries if s == "low"})
            hi_ids = sorted({ru["rule_id"] for ru, s in entries if s == "high"
                             and ((ru.get("threshold_high_inclusive") is False) != inclusive)})
            limitations.append(
                f"Inclusivity disagreement at £{v:,.0f}: low-bound rules {', '.join(low_ids)} read a payment of exactly "
                f"£{v:,.0f} as {'at or above' if inclusive else 'below'} the threshold, while high-bound rules "
                f"{', '.join(hi_ids)} read it the other way. The low-bound reading is used (the rule that opens the band "
                f"above the threshold governs it).")
        comp = any(COMPETITION_RE.search(ru.get("required_action") or "") for ru, _ in entries)
        thresholds.append({
            "value": v,
            "inclusive": bool(inclusive),
            "competition_triggering": bool(comp),
            "rule_ids": sorted({ru["rule_id"] for ru, _ in entries}, key=lambda x: int(x.split("-")[1])),
        })
    limitations.append(
        "Competition-triggering definition (auditor decision 2026-11-29): a threshold triggers competition only when at "
        "least one rule citing it requires quotes or tenders from more than one source (required_action matches "
        "three|five|tenders|Invitation to Tender|competitive tender, case-insensitive); 'at least one quote' does not.")
    # publication threshold
    pub_vals, pub_ids = [], []
    for rule in r["rules"]:
        if re.search(r"contract notice", rule.get("required_action") or "", re.I):
            nums = [rule.get(k) for k in ("threshold_low", "threshold_high") if _num(rule.get(k))]
            if nums:
                pub_vals.append(min(nums))
                pub_ids.append(rule["rule_id"])
    pub = min(pub_vals) if pub_vals else None
    pub_ids = sorted({rid for rid, val in zip(pub_ids, pub_vals) if val == pub}) if pub is not None else []
    ext_ids = [ru["rule_id"] for ru in r["rules"] if re.search(r"extension", ru.get("condition") or "", re.I)]
    var_ids = [ru["rule_id"] for ru in r["rules"] if re.search(r"variation", ru.get("condition") or "", re.I)]
    anti_ids = [ru["rule_id"] for ru in r["rules"] if ru.get("type") == "anti-avoidance"]
    extras = {"publication_threshold": pub, "publication_rule_ids": pub_ids, "extension_rule_ids": ext_ids,
              "variation_rule_ids": var_ids, "anti_avoidance_rule_ids": anti_ids,
              "null_parameters": [k for k, p in (r.get("parameters") or {}).items()
                                  if isinstance(p, dict) and p.get("value") is None]}
    return thresholds, limitations, ref_bounds, extras


def to_pence(x):
    return int(round(float(x) * 100))


def at_or_above_p(amount_p, t_p, inclusive):
    return amount_p >= t_p if inclusive else amount_p > t_p


def tkey(v):
    return f"t_{int(v) if float(v).is_integer() else v}"


if __name__ == "__main__":
    r = load_rules()
    th, lim, refs, ex = derive_thresholds(r)
    for t in th:
        print(t)
    for l in lim:
        print("LIMITATION:", l)
    print("ref bounds (not tested):", len(refs), sorted({x["ref"] for x in refs}))
    print(ex)
