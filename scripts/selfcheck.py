"""selfcheck.py: independently re-derive one flagged item per test that ran.

Does NOT import analyse.py or ledger_common.py: fresh pandas code over spend-clean.csv / notices-clean.csv.
Writes outputs/analytics-full/selfcheck.json (a JSON list).
"""
import difflib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "outputs" / "analytics-full"
A = json.load(open(ROOT / "outputs" / "analytics.json"))
S = pd.read_csv(FULL / "spend-clean.csv", dtype={"row_id": str})
S["d"] = pd.to_datetime(S["pay_date"])
S["p"] = (S["Net amount"] * 100).round().astype("int64")
by_id = S.set_index("row_id")
MC = A["population"]["months_covered"]
WSTART = pd.Timestamp(A["population"]["date_min"])
results = []


def ge(p, tp, inc):
    return p >= tp if inc else p > tp


def add(test, ok, row_id, expected, found, **kw):
    results.append({"test": test, "pass": bool(ok), "row_id": row_id, "expected": expected, "found": found, **kw})


T = A["tests"]

# 1 threshold_clustering: payment is in [0.9T, T) and the band count matches
t = T["threshold_clustering"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    th = next(x for x in A["thresholds"] if x["value"] == it["threshold"])
    tp, inc = int(round(th["value"] * 100)), th["inclusive"]
    p = int(by_id.loc[it["row_id"], "p"])
    in_band = ge(p, tp * 9 // 10, inc) and not ge(p, tp, inc)
    cnt = int(sum(ge(x, tp * 9 // 10, inc) and not ge(x, tp, inc) for x in S["p"]))
    key = f"t_{int(th['value'])}"
    add("threshold_clustering", in_band and cnt == t[key]["payments"], it["row_id"],
        {"in_band": True, "band_payments": t[key]["payments"]}, {"in_band": in_band, "band_payments": cnt},
        threshold=th["value"])

# 2 split_purchases: window total, count, single supplier, span <= 30 days, each below T, total at/above T
t = T["split_purchases"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    w = pd.read_csv(FULL / "split-purchases-windows.csv").set_index("window_id").loc[it["window_id"]]
    ids = w["row_ids"].split(";")
    rows = by_id.loc[ids]
    th = next(x for x in A["thresholds"] if x["value"] == w["threshold"])
    tp, inc = int(round(th["value"] * 100)), th["inclusive"]
    tot = int(rows["p"].sum())
    ok = (rows["supplier_norm"].nunique() == 1 and (rows["d"].max() - rows["d"].min()).days <= 30
          and all(not ge(x, tp, inc) for x in rows["p"]) and ge(tot, tp, inc) and len(rows) >= 2
          and abs(tot / 100 - float(w["window_total"])) < 0.005 and len(rows) == int(w["n_payments"]))
    add("split_purchases", ok, ids[0], {"window_total": float(w["window_total"]), "n_payments": int(w["n_payments"])},
        {"window_total": round(tot / 100, 2), "n_payments": int(len(rows)),
         "span_days": int((rows["d"].max() - rows["d"].min()).days)}, window_id=it["window_id"])

# 3 high_value_suppliers: supplier total and annualised estimate
t = T["high_value_suppliers"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    sub = S[S["supplier_norm"] == it["supplier_norm"]]
    tot = round(float(sub["Net amount"].sum()), 2)
    ann = round(tot * 12 / MC, 2)
    f = pd.read_csv(FULL / "high-value-suppliers.csv").set_index("supplier_norm").loc[it["supplier_norm"]]
    ok = abs(tot - float(f["total_gbp"])) < 0.01 and abs(ann - float(f["annualised_estimate"])) < 0.01 and len(sub) == int(f["n_payments"])
    add("high_value_suppliers", ok, it["row_ids"][0], {"total_gbp": float(f["total_gbp"]), "annualised_estimate": float(f["annualised_estimate"]),
                                                       "n_payments": int(f["n_payments"])},
        {"total_gbp": tot, "annualised_estimate": ann, "n_payments": int(len(sub))}, supplier_norm=it["supplier_norm"])

# 4 off_contract: re-derive match class for the first item against active notices
t = T["off_contract"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    N = pd.read_csv(FULL / "notices-clean.csv", dtype={"notice_id": str})
    act = sorted(set(N.loc[N["active_in_window"].astype(str) == "True", "supplier_norm"].dropna()))
    s = it["supplier_norm"]
    exact = s in act
    best = max((difflib.SequenceMatcher(None, s, n).ratio() for n in act), default=0.0)
    if exact:
        found = "exact"
    elif best >= 0.85:
        found = "near_ratio"
    else:
        found = "none_or_near_contain"
    exp = it["match_class"] if it["match_class"] in ("exact", "near_ratio") else "none_or_near_contain"
    add("off_contract", found == exp, it["row_ids"][0], {"match_class": it["match_class"]},
        {"match_class": found, "best_ratio": round(best, 4)}, supplier_norm=s)

# 5 duplicates: group membership re-derived
t = T["duplicates"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    first = by_id.loc[it["row_ids"][0]]
    same = S[(S["supplier_norm"] == first["supplier_norm"]) & (S["p"] == first["p"])].sort_values(["d", "sheet_row"])
    groups, cur = [], []
    for _, r in same.iterrows():
        if cur and (r["d"] - cur[-1]["d"]).days > 7:
            groups.append(cur)
            cur = []
        cur.append(r)
    groups.append(cur)
    g = next(gr for gr in groups if any(x["row_id"] == it["row_ids"][0] for x in gr))
    members = sorted(x["row_id"] for x in g)
    tier = "same_timestamp" if len({str(x["Date"]) for x in g}) == 1 else "different_time"
    add("duplicates", members == sorted(it["row_ids"]) and tier == it["tier"], it["row_ids"][0],
        {"members": sorted(it["row_ids"]), "tier": it["tier"]}, {"members": members, "tier": tier}, group_id=it["group_id"])

# 6 expired_notice_spend: every notice ends before window start; total matches
t = T["expired_notice_spend"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    N = pd.read_csv(FULL / "notices-clean.csv", dtype={"notice_id": str})
    ns = N[N["supplier_norm"] == it["supplier_norm"]]
    ends = pd.to_datetime(ns["end_date"], errors="coerce")
    all_expired = bool(len(ns)) and ends.notna().all() and bool((ends < WSTART).all())
    tot = round(float(S.loc[S["supplier_norm"] == it["supplier_norm"], "Net amount"].sum()), 2)
    add("expired_notice_spend", all_expired and abs(tot - it["total_gbp"]) < 0.01, it["row_ids"][0],
        {"all_notices_ended_before_window": True, "total_gbp": it["total_gbp"]},
        {"all_notices_ended_before_window": all_expired, "total_gbp": tot, "latest_end": str(ends.max().date())},
        supplier_norm=it["supplier_norm"])

# 7 spend_vs_award: ratio re-derived
t = T["spend_vs_award"]
if not t.get("skipped") and t["top20"]:
    it = t["top20"][0]
    N = pd.read_csv(FULL / "notices-clean.csv", dtype={"notice_id": str})
    n = N[(N["notice_id"] == it["notice_id"]) & (N["supplier_norm"] == it["supplier_norm"])].iloc[0]
    yrs = (pd.Timestamp(n["end_date"]) - pd.Timestamp(n["start_date"])).days / 365.25
    rate = float(n["awarded_value"]) / yrs
    ann = round(float(S.loc[S["supplier_norm"] == it["supplier_norm"], "Net amount"].sum()) * 12 / MC, 2)
    ratio = round(ann / rate, 4)
    add("spend_vs_award", abs(ratio - it["ratio"]) < 0.001 and int(n["n_suppliers_on_notice"]) == 1 and float(n["awarded_value"]) > 0,
        it["row_ids"][0], {"ratio": it["ratio"]}, {"ratio": ratio, "award_annual_rate": round(rate, 2), "annualised_estimate": ann},
        supplier_norm=it["supplier_norm"], notice_id=it["notice_id"])

ran = [k for k, v in T.items() if not v.get("skipped")]
covered = {r["test"] for r in results}
for k in ran:
    if k not in covered:
        results.append({"test": k, "pass": False, "row_id": "", "expected": "a flagged item", "found": "no top20 item to check"})
json.dump(results, open(FULL / "selfcheck.json", "w"), indent=1, default=str)
for r in results:
    print(f"{r['test']}: {'PASS' if r['pass'] else 'FAIL'} {r['row_id']}")
print(f"{sum(r['pass'] for r in results)}/{len(results)} passed")
