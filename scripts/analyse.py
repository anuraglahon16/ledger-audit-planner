"""analyse.py: spend-clean.csv (+ notices-clean.csv) + rules.json -> outputs/analytics.json + analytics-full/*.csv

Every threshold is derived from rules.json at run time. Prints short summaries only.
"""
import difflib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ledger_common import (FULL, OUT, POPULATION_FLOOR_LABEL, load_rules, derive_thresholds,  # noqa: E402
                           at_or_above_p, tkey)

CAVEAT = ("A missing contract notice is a prompt to check the council's register, never evidence of off-contract spend.")
CF_NOTE = ("Contracts Finder holds only awards above its publication threshold, so smaller contracts never appear there.")
GENERIC_TOKENS = {"SERVICES", "SERVICE", "GROUP", "HOMES", "TRUST", "COUNCIL", "SOLUTIONS", "SUPPORT", "HEALTHCARE",
                  "LIVING", "SCHOOL", "ENGLAND", "BERKSHIRE", "NEWBURY", "READING", "LONDON", "COMPANY", "CONSULTING",
                  "ASSOCIATES", "HOLDINGS", "INTERNATIONAL", "SYSTEMS", "PARTNERS", "PARTNERSHIP", "TRADING",
                  "NATIONAL", "SOUTHERN", "COMMUNITY", "FOUNDATION", "CHARITY", "LIMITED", "CENTRE", "CARE",
                  "MANAGEMENT", "BRITISH", "SOUTH", "NORTH", "EASTERN", "WESTERN", "SUPPLIES", "TECHNOLOGY",
                  "TECHNOLOGIES", "ENTERPRISES", "HEALTH", "EDUCATION", "TRAINING", "CONSULTANCY", "AND"}
MONEY = lambda x: round(float(x), 2)  # noqa: E731


def months_covered(dmin, dmax):
    return (dmax.year - dmin.year) * 12 + dmax.month - dmin.month + 1


def dominant(series_tag, series_amt):
    s = pd.DataFrame({"t": series_tag, "a": series_amt}).groupby("t")["a"].sum().sort_values(ascending=False)
    return s.index[0]


def main():
    rules = load_rules()
    rule_ids_all = {r["rule_id"] for r in rules["rules"]}
    thresholds, th_lims, ref_bounds, ex = derive_thresholds(rules)
    sc = pd.read_csv(FULL / "spend-clean.csv", dtype={"row_id": str})
    log = json.load(open(FULL / "cleaning-log.json"))
    sc["pay_date"] = pd.to_datetime(sc["pay_date"])
    sc["pence"] = (sc["Net amount"] * 100).round().astype("int64")
    dmin, dmax = sc["pay_date"].min(), sc["pay_date"].max()
    # window from the full raw population (all rows), recorded in the log
    wstart = pd.Timestamp(log["spend_window"]["start"])
    wend = pd.Timestamp(log["spend_window"]["end"])
    mc = months_covered(wstart, wend)
    af = 12 / mc
    skipped = [{"test": f"bands at {b['ref']} ({b['rule_id']} {b['side']} bound)",
                "reason": f"parameter {b['ref']} is null in rules.json; statutory threshold not supplied by the auditor"}
               for b in ref_bounds]
    limitations = [
        f"The population is {POPULATION_FLOOR_LABEL}, so split-purchase and duplicate counts are lower bounds.",
        "Date is the payment-run timestamp shared by many rows, not an invoice date; all windows use its calendar date.",
        "Rows with supplier 'Redacted' are excluded from every supplier-level test (one label covers many payees).",
        f"Every annualised figure is an estimate equal to total x 12 / months_covered ({mc} months); it is labelled annualised_estimate.",
        "Tagging is by keyword regex on Service, Expenditure category and Narrative (first match wins); social-care "
        "'Third Party Payments | Private Contractors' rows are tagged care_or_education_placement as commissioned care. "
        "Tags are indicators of payment type, not verified classifications.",
        "Bounds that cite named statutory thresholds (threshold_relevant, threshold_goods_services, threshold_works_concession, "
        "threshold_light_touch) are null in rules.json and are not tested.",
    ] + th_lims
    excluded = {k: {"rows": v["rows"], "gbp": v["gbp"], "reason": v["reason"]} for k, v in log["exclusions"].items()}
    tags = {t: {"rows": int((sc["tag"] == t).sum()), "gbp": MONEY(sc.loc[sc["tag"] == t, "Net amount"].sum())}
            for t in ["general_procurement", "care_or_education_placement", "grant", "agency_staff", "premises_non_procurement"]}
    population = {
        "files": sorted(log["workbooks"]), "rows_raw": log["rows_raw"], "rows_after_exclusions": int(len(sc)),
        "date_min": str(wstart.date()), "date_max": str(wend.date()), "months_covered": mc,
        "annualisation_factor": round(af, 6), "total_gbp": MONEY(sc["Net amount"].sum()),
        "excluded": excluded, "tags": tags, "limitations": limitations,
    }
    base_cols = ["row_id", "source_file", "sheet_row", "pay_date", "Date", "Service", "Expenditure category",
                 "Narrative", "Net amount", "Supplier name", "supplier_norm", "tag"]
    tests = {}

    # ---------------- 1. threshold_clustering ----------------
    tc = {"skipped": False, "parameters": {"below_band": "[0.9T, T) respecting inclusivity", "comparator_band": "[T, 1.1T)",
                                           "baseline": "share of all payments per 10%-of-T band from 0.5T to 1.5T"},
          "rule_ids": sorted({r for t in thresholds for r in t["rule_ids"]}, key=lambda x: int(x[4:])),
          "file": "outputs/analytics-full/threshold-clustering.csv"}
    clus_rows = []
    n_all = len(sc)
    top_all = []
    for t in thresholds:
        T, inc = t["value"], t["inclusive"]
        tp = int(round(T * 100))
        above = sc["pence"].map(lambda p: at_or_above_p(p, tp, inc))
        lo = sc["pence"].map(lambda p: at_or_above_p(p, tp * 9 // 10, inc))
        hi = sc["pence"].map(lambda p: at_or_above_p(p, tp * 11 // 10, inc))
        below = lo & ~above
        comp = above & ~hi
        b = sc[below]
        baseline = {}
        for k in range(5, 15):
            m = sc["pence"].map(lambda p: at_or_above_p(p, tp * k // 10, inc) and not at_or_above_p(p, tp * (k + 1) // 10, inc))
            baseline[f"band_{k * 10}pct"] = {"payments": int(m.sum()), "share": round(float(m.sum()) / n_all, 6)}
        top_sup = b.groupby("supplier_norm")["row_id"].count().sort_values(ascending=False).head(5)
        entry = {
            "threshold": T, "inclusive": inc, "payments": int(below.sum()), "gbp": MONEY(b["Net amount"].sum()),
            "comparator_payments": int(comp.sum()), "comparator_gbp": MONEY(sc.loc[comp, "Net amount"].sum()),
            "share_below": round(float(below.sum()) / n_all, 6), "share_comparator": round(float(comp.sum()) / n_all, 6),
            "suppliers_in_band": int(b["supplier_norm"].nunique()),
            "top_supplier_payments": int(top_sup.iloc[0]) if len(top_sup) else 0,
            "baseline": baseline,
            "tag_split": {tg: int((b["tag"] == tg).sum()) for tg in tags},
            "top_suppliers": [{"supplier_norm": s, "payments": int(n)} for s, n in top_sup.items()],
        }
        tc[tkey(T)] = entry
        if len(b):
            bb = b.copy()
            bb["threshold"] = T
            clus_rows.append(bb[base_cols + ["threshold"]])
            for _, r in b.sort_values("Net amount", ascending=False).iterrows():
                top_all.append({"row_id": r["row_id"], "threshold": T, "amount": MONEY(r["Net amount"]),
                                "supplier_norm": r["supplier_norm"], "tag": r["tag"], "pay_date": str(r["pay_date"].date())})
    cdf = pd.concat(clus_rows) if clus_rows else pd.DataFrame(columns=base_cols + ["threshold"])
    cdf.to_csv(FULL / "threshold-clustering.csv", index=False)
    tc["payments"] = int(len(cdf))
    tc["gbp"] = MONEY(cdf["Net amount"].sum()) if len(cdf) else 0.0
    gp_first = sorted(top_all, key=lambda x: (x["tag"] != "general_procurement", -x["threshold"], -x["amount"]))
    tc["top20"] = gp_first[:20]
    tests["threshold_clustering"] = tc

    # ---------------- 2. split_purchases ----------------
    comp_ts = [t for t in thresholds if t["competition_triggering"]]
    win_rows, win_members = [], []
    wid = 0
    for t in comp_ts:
        T, inc = t["value"], t["inclusive"]
        tp = int(round(T * 100))
        cand = sc[~sc["pence"].map(lambda p: at_or_above_p(p, tp, inc))].sort_values(["supplier_norm", "pay_date", "sheet_row"])
        for sup, g in cand.groupby("supplier_norm", sort=True):
            g = g.reset_index(drop=True)
            i = 0
            while i < len(g):
                end = g.loc[i, "pay_date"] + pd.Timedelta(days=30)
                j = i
                while j + 1 < len(g) and g.loc[j + 1, "pay_date"] <= end:
                    j += 1
                w = g.loc[i:j]
                tot = int(w["pence"].sum())
                if len(w) >= 2 and at_or_above_p(tot, tp, inc):
                    wid += 1
                    wname = f"W{wid:05d}"
                    win_rows.append({"window_id": wname, "threshold": T, "supplier_norm": sup,
                                     "window_total": round(tot / 100, 2), "n_payments": int(len(w)),
                                     "dominant_tag": dominant(w["tag"], w["Net amount"]),
                                     "first_date": str(w["pay_date"].min().date()), "last_date": str(w["pay_date"].max().date()),
                                     "row_ids": ";".join(w["row_id"])})
                    win_members += [{"window_id": wname, "row_id": rid, "threshold": T} for rid in w["row_id"]]
                    i = j + 1
                else:
                    i += 1
    wdf = pd.DataFrame(win_rows, columns=["window_id", "threshold", "supplier_norm", "window_total", "n_payments",
                                          "dominant_tag", "first_date", "last_date", "row_ids"])
    wdf.to_csv(FULL / "split-purchases-windows.csv", index=False)
    pd.DataFrame(win_members, columns=["window_id", "row_id", "threshold"]).to_csv(FULL / "split-purchases-rows.csv", index=False)
    sp = {"skipped": False,
          "parameters": {"window_days": 30, "min_payments": 2, "each_payment": "below T", "window_total": "at or above T",
                         "thresholds": [t["value"] for t in comp_ts], "overlap": "non-overlapping; next window starts after the last payment of the previous"},
          "rule_ids": sorted(set(ex["anti_avoidance_rule_ids"]) | {r for t in comp_ts for r in t["rule_ids"]}, key=lambda x: int(x[4:])),
          "files": ["outputs/analytics-full/split-purchases-windows.csv", "outputs/analytics-full/split-purchases-rows.csv"],
          "windows": int(len(wdf)), "rows": int(wdf["n_payments"].sum()) if len(wdf) else 0,
          "gbp": MONEY(wdf["window_total"].sum()) if len(wdf) else 0.0}
    for grp, mask in [("general_procurement", wdf["dominant_tag"] == "general_procurement"),
                      ("care_or_education_placement", wdf["dominant_tag"] == "care_or_education_placement"),
                      ("other_tags", ~wdf["dominant_tag"].isin(["general_procurement", "care_or_education_placement"]))]:
        s = wdf[mask]
        sp[grp] = {"windows": int(len(s)), "rows": int(s["n_payments"].sum()) if len(s) else 0,
                   "gbp": MONEY(s["window_total"].sum()) if len(s) else 0.0, "suppliers": int(s["supplier_norm"].nunique())}
    for t in comp_ts:
        s = wdf[wdf["threshold"] == t["value"]]
        g = s[s["dominant_tag"] == "general_procurement"]
        sp[tkey(t["value"])] = {"windows": int(len(s)), "gbp": MONEY(s["window_total"].sum()) if len(s) else 0.0,
                                "general_procurement_windows": int(len(g)),
                                "general_procurement_gbp": MONEY(g["window_total"].sum()) if len(g) else 0.0}
    topw = wdf.assign(_gp=wdf["dominant_tag"] != "general_procurement").sort_values(["_gp", "window_total"], ascending=[True, False]).head(20)
    sp["top20"] = [{"window_id": r.window_id, "threshold": r.threshold, "supplier_norm": r.supplier_norm,
                    "window_total": r.window_total, "n_payments": int(r.n_payments), "dominant_tag": r.dominant_tag,
                    "row_ids": r.row_ids.split(";")} for r in topw.itertuples()]
    tests["split_purchases"] = sp

    # ---------------- 3. high_value_suppliers ----------------
    low_comp = min(comp_ts, key=lambda t: t["value"]) if comp_ts else None
    agg = sc.groupby("supplier_norm").agg(total_gbp=("Net amount", "sum"), n_payments=("row_id", "count"),
                                          supplier_names=("Supplier name", lambda s: "; ".join(sorted(set(s)))[:300]),
                                          row_ids_sample=("row_id", lambda s: ";".join(list(s)[:5])))
    agg["total_gbp"] = agg["total_gbp"].round(2)
    agg["annualised_estimate"] = (agg["total_gbp"] * 12 / mc).round(2)
    agg["dominant_tag"] = sc.groupby(["supplier_norm", "tag"])["Net amount"].sum().reset_index().sort_values(
        "Net amount", ascending=False).drop_duplicates("supplier_norm").set_index("supplier_norm")["tag"]
    if low_comp is None:
        tests["high_value_suppliers"] = {"skipped": True, "reason": "no competition-triggering threshold in rules.json"}
        hv = agg.iloc[0:0].copy()
    else:
        lp = int(round(low_comp["value"] * 100))
        hv = agg[agg["annualised_estimate"].map(lambda v: at_or_above_p(int(round(v * 100)), lp, low_comp["inclusive"]))].copy()
        hv = hv.sort_values("annualised_estimate", ascending=False)
    hv["match_class"] = "not_tested"

    # ---------------- notices ----------------
    npath = FULL / "notices-clean.csv"
    contracts_present = bool(log["notices"].get("contracts_present")) and npath.exists()
    nl = log["notices"]
    contracts = {"contracts_present": contracts_present, "caveat": CAVEAT, "contracts_finder_note": CF_NOTE}
    matching = {}
    if contracts_present:
        nt = pd.read_csv(npath, dtype={"notice_id": str})
        nt["end_date"] = pd.to_datetime(nt["end_date"], errors="coerce")
        nt["start_date"] = pd.to_datetime(nt["start_date"], errors="coerce")
        contracts.update({"rows_loaded": nl["rows_loaded"], "rows_kept": nl["rows_kept_council"],
                          "notice_supplier_rows": nl["notice_supplier_rows"],
                          "organisation_spellings": nl["organisation_spellings"],
                          "filters": [nl["organisation_filter"], nl["active_filter"]],
                          "notices_active_in_window": nl["notices_active_in_window"],
                          "notices_expired_before_window": nl["notices_expired_before_window"],
                          "warnings": nl["warnings"]})
        active = nt[nt["active_in_window"].astype(str) == "True"]
        act_norms = sorted(set(active["supplier_norm"].dropna()))
        all_norms = set(nt["supplier_norm"].dropna())

        def tokens(s):
            return {w for w in s.split() if len(w) >= 5 and w.isalpha() and w not in GENERIC_TOKENS}

        act_tok = {n: tokens(n) for n in act_norms}

        def match_class(s):
            if s in act_tok:
                return "exact", s
            best, br = None, 0.0
            for n in act_norms:
                r = difflib.SequenceMatcher(None, s, n).ratio()
                if r > br:
                    best, br = n, r
            if br >= 0.85:
                return "near_ratio", best
            st = tokens(s)
            for n in act_norms:
                if st & act_tok[n]:
                    return "near_contain", n
            return "none", ""

    # ---------------- 4. off_contract ----------------
    pub = ex["publication_threshold"]
    if not contracts_present:
        tests["off_contract"] = {"skipped": True, "reason": "contracts.csv absent"}
        skipped.append({"test": "off_contract", "reason": "contracts.csv absent"})
    elif pub is None:
        tests["off_contract"] = {"skipped": True, "reason": "no rule in rules.json requires publishing a contract notice"}
        skipped.append({"test": "off_contract", "reason": "no publication threshold"})
    else:
        pp = int(round(pub * 100))
        pub_inc = next((t["inclusive"] for t in thresholds if t["value"] == pub), True)
        tested = hv[hv["annualised_estimate"].map(lambda v: at_or_above_p(int(round(v * 100)), pp, pub_inc))]
        cands = {}
        for s in tested.index:
            mcls, other = match_class(s)
            hv.loc[s, "match_class"] = mcls
            cands[s] = other
        counts = {k: int((hv.loc[tested.index, "match_class"] == k).sum()) for k in ["exact", "near_ratio", "near_contain", "none"]}
        matching = dict(counts, tested_suppliers=int(len(tested)),
                        note="near_ratio and near_contain are candidates for manual review and are never counted as matches.")
        nm = hv.loc[tested.index]
        nn = nm[nm["match_class"] == "none"]
        near = nm[nm["match_class"].isin(["near_ratio", "near_contain"])]
        oc = {"skipped": False,
              "parameters": {"publication_threshold": pub, "basis": "annualised_estimate at or above the publication threshold",
                             "notices": "active in the spend window", "near_ratio_min": 0.85, "near_contain_min_token_letters": 5},
              "rule_ids": ex["publication_rule_ids"], "file": "outputs/analytics-full/high-value-suppliers.csv",
              "suppliers_tested": int(len(tested)), "exact": counts["exact"], "near_candidates": int(len(near)),
              "no_notice_found": counts["none"], "no_notice_found_gbp": MONEY(nn["total_gbp"].sum()),
              "no_notice_found_annualised_estimate": MONEY(nn["annualised_estimate"].sum()),
              "no_notice_found_general_procurement": int((nn["dominant_tag"] == "general_procurement").sum()),
              "caveat": CAVEAT, "contracts_finder_note": CF_NOTE,
              "top20": [{"supplier_norm": s, "match_class": r.match_class, "candidate_notice_supplier": cands.get(s, ""),
                         "total_gbp": r.total_gbp, "annualised_estimate": r.annualised_estimate, "dominant_tag": r.dominant_tag,
                         "row_ids": r.row_ids_sample.split(";")}
                        for s, r in nm.assign(_o=(nm["match_class"] != "none")).sort_values(
                            ["_o", "annualised_estimate"], ascending=[True, False]).head(20).iterrows()]}
        tests["off_contract"] = oc

    # write high-value file (after match classes)
    if "high_value_suppliers" not in tests:
        hvout = hv.reset_index()[["supplier_norm", "supplier_names", "n_payments", "total_gbp", "annualised_estimate",
                                  "dominant_tag", "match_class", "row_ids_sample"]]
        hvout.to_csv(FULL / "high-value-suppliers.csv", index=False)
        tests["high_value_suppliers"] = {
            "skipped": False,
            "parameters": {"basis": "annualised_estimate = total x 12 / months_covered", "months_covered": mc,
                           "min_annualised_estimate": low_comp["value"], "inclusive": low_comp["inclusive"]},
            "rule_ids": low_comp["rule_ids"], "file": "outputs/analytics-full/high-value-suppliers.csv",
            "suppliers": int(len(hv)), "total_gbp": MONEY(hv["total_gbp"].sum()),
            "annualised_estimate": MONEY(hv["annualised_estimate"].sum()),
            "by_dominant_tag": {tg: {"suppliers": int((hv["dominant_tag"] == tg).sum()),
                                     "total_gbp": MONEY(hv.loc[hv["dominant_tag"] == tg, "total_gbp"].sum())} for tg in tags},
            "top20": [{"supplier_norm": s, "total_gbp": r.total_gbp, "annualised_estimate": r.annualised_estimate,
                       "n_payments": int(r.n_payments), "dominant_tag": r.dominant_tag, "row_ids": r.row_ids_sample.split(";")}
                      for s, r in hv.head(20).iterrows()],
        }

    # ---------------- 5. duplicates ----------------
    groups, gmembers = [], []
    gid = 0
    for (sup, pen), g in sc.groupby(["supplier_norm", "pence"]):
        if len(g) < 2:
            continue
        g = g.sort_values(["pay_date", "sheet_row"])
        chain = [g.iloc[0]]
        rows_l = list(g.itertuples(index=False))
        cur = [rows_l[0]]
        chains = []
        for r in rows_l[1:]:
            if (r.pay_date - cur[-1].pay_date).days <= 7:
                cur.append(r)
            else:
                chains.append(cur)
                cur = [r]
        chains.append(cur)
        for ch in chains:
            if len(ch) < 2:
                continue
            gid += 1
            gname = f"D{gid:05d}"
            tier = "same_timestamp" if len({str(x.Date) for x in ch}) == 1 else "different_time"
            tg = pd.Series([x.tag for x in ch]).value_counts().index[0]
            groups.append({"group_id": gname, "tier": tier, "supplier_norm": sup, "amount": round(pen / 100, 2), "tag": tg,
                           "n_rows": len(ch), "row_ids": ";".join(x.row_id for x in ch)})
            gmembers += [{"group_id": gname, "tier": tier, "row_id": x.row_id} for x in ch]
    gdf = pd.DataFrame(groups, columns=["group_id", "tier", "supplier_norm", "amount", "tag", "n_rows", "row_ids"])
    gdf.to_csv(FULL / "duplicates-groups.csv", index=False)
    pd.DataFrame(gmembers, columns=["group_id", "tier", "row_id"]).to_csv(FULL / "duplicates-rows.csv", index=False)
    du = {"skipped": False,
          "parameters": {"match": "same supplier_norm and same Net amount in integer pence", "window_days": 7,
                         "chaining": "payments within 7 calendar days of the previous one are chained into one group",
                         "tiers": {"same_timestamp": "all rows share one Date timestamp", "different_time": "otherwise"}},
          "rule_ids": [], "files": ["outputs/analytics-full/duplicates-groups.csv", "outputs/analytics-full/duplicates-rows.csv"]}
    for tier in ["same_timestamp", "different_time"]:
        s = gdf[gdf["tier"] == tier]
        # gbp = value of the repeat payments (all rows beyond the first in each group)
        du[tier] = {"groups": int(len(s)), "rows": int(s["n_rows"].sum()) if len(s) else 0,
                    "gbp": MONEY((s["amount"] * s["n_rows"]).sum()) if len(s) else 0.0,
                    "repeat_gbp": MONEY((s["amount"] * (s["n_rows"] - 1)).sum()) if len(s) else 0.0,
                    "general_procurement_groups": int((s["tag"] == "general_procurement").sum())}
    du["groups"] = int(len(gdf))
    tg = gdf.assign(_t=gdf["tier"] != "same_timestamp").sort_values(["_t", "amount"], ascending=[True, False]).head(20)
    du["top20"] = [{"group_id": r.group_id, "tier": r.tier, "supplier_norm": r.supplier_norm, "amount": r.amount,
                    "tag": r.tag, "n_rows": int(r.n_rows), "row_ids": r.row_ids.split(";")} for r in tg.itertuples()]
    tests["duplicates"] = du

    # ---------------- 6. expired_notice_spend ----------------
    if not contracts_present:
        tests["expired_notice_spend"] = {"skipped": True, "reason": "contracts.csv absent"}
        skipped.append({"test": "expired_notice_spend", "reason": "contracts.csv absent"})
    else:
        rows = []
        for s, r in agg.iterrows():
            if s not in all_norms:
                continue
            ns = nt[nt["supplier_norm"] == s]
            if ns["end_date"].isna().any():
                continue
            if (ns["end_date"] < wstart).all():
                rows.append({"supplier_norm": s, "total_gbp": r.total_gbp, "annualised_estimate": r.annualised_estimate,
                             "latest_end_date": str(ns["end_date"].max().date()),
                             "notice_ids": ";".join(sorted(set(ns["notice_id"]))), "dominant_tag": r.dominant_tag,
                             "row_ids_sample": r.row_ids_sample})
        edf = pd.DataFrame(rows, columns=["supplier_norm", "total_gbp", "annualised_estimate", "latest_end_date", "notice_ids",
                                          "dominant_tag", "row_ids_sample"]).sort_values("annualised_estimate", ascending=False)
        edf.to_csv(FULL / "expired-notice-spend.csv", index=False)
        tests["expired_notice_spend"] = {
            "skipped": False,
            "parameters": {"match": "exact supplier_norm", "condition": "every notice for the supplier has an end date before the spend window start",
                           "window_start": str(wstart.date())},
            "rule_ids": ex["extension_rule_ids"], "file": "outputs/analytics-full/expired-notice-spend.csv",
            "suppliers": int(len(edf)), "total_gbp": MONEY(edf["total_gbp"].sum()),
            "annualised_estimate": MONEY(edf["annualised_estimate"].sum()), "caveat": CAVEAT,
            "top20": [{"supplier_norm": r.supplier_norm, "total_gbp": r.total_gbp, "annualised_estimate": r.annualised_estimate,
                       "latest_end_date": r.latest_end_date, "notice_ids": r.notice_ids.split(";"),
                       "row_ids": r.row_ids_sample.split(";")} for r in edf.head(20).itertuples()]}

    # ---------------- 7. spend_vs_award ----------------
    if not contracts_present:
        tests["spend_vs_award"] = {"skipped": True, "reason": "contracts.csv absent"}
        skipped.append({"test": "spend_vs_award", "reason": "contracts.csv absent"})
    else:
        live = active[(active["n_suppliers_on_notice"] == 1) & (active["awarded_value"] > 0)]
        rows, no_dates = [], 0
        for s, r in agg.iterrows():
            ln = live[live["supplier_norm"] == s]
            if ln["notice_id"].nunique() != 1:
                continue
            n = ln.iloc[0]
            if pd.isna(n["start_date"]) or pd.isna(n["end_date"]) or n["end_date"] <= n["start_date"]:
                no_dates += 1
                continue
            years = (n["end_date"] - n["start_date"]).days / 365.25
            rate = n["awarded_value"] / years
            rows.append({"supplier_norm": s, "ratio": round(r.annualised_estimate / rate, 4),
                         "annualised_estimate": r.annualised_estimate, "award_annual_rate": round(rate, 2),
                         "notice_id": n["notice_id"], "awarded_value": n["awarded_value"],
                         "contract_years": round(years, 4), "flag": bool(r.annualised_estimate / rate >= 1.25),
                         "row_ids_sample": r.row_ids_sample})
        vdf = pd.DataFrame(rows, columns=["supplier_norm", "ratio", "annualised_estimate", "award_annual_rate", "notice_id",
                                          "awarded_value", "contract_years", "flag", "row_ids_sample"]).sort_values("ratio", ascending=False)
        vdf.to_csv(FULL / "spend-vs-award.csv", index=False)
        fl = vdf[vdf["flag"]]
        tests["spend_vs_award"] = {
            "skipped": False,
            "parameters": {"match": "exact supplier_norm to exactly one live single-supplier notice with Awarded Value > 0",
                           "award_annual_rate": "Awarded Value / contract years (start to end date, days / 365.25)",
                           "flag_ratio_min": 1.25},
            "rule_ids": ex["variation_rule_ids"], "file": "outputs/analytics-full/spend-vs-award.csv",
            "suppliers_compared": int(len(vdf)), "skipped_no_dates": no_dates, "flagged": int(len(fl)),
            "flagged_annualised_estimate": MONEY(fl["annualised_estimate"].sum()),
            "flagged_award_annual_rate": MONEY(fl["award_annual_rate"].sum()),
            "top20": [{"supplier_norm": r.supplier_norm, "ratio": r.ratio, "annualised_estimate": r.annualised_estimate,
                       "award_annual_rate": r.award_annual_rate, "notice_id": r.notice_id, "flag": bool(r.flag),
                       "row_ids": r.row_ids_sample.split(";")} for r in vdf.head(20).itertuples()]}

    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "scripts": ["scripts/ledger_common.py", "scripts/clean.py", "scripts/analyse.py"],
           "population": population, "thresholds": thresholds, "skipped": skipped, "contracts": contracts,
           "matching": matching, "tests": tests}
    cited = {r for t in thresholds for r in t["rule_ids"]} | {r for v in tests.values() for r in v.get("rule_ids", [])}
    missing = cited - rule_ids_all
    if missing:
        raise SystemExit(f"STOP: cited rule_ids not in rules.json: {missing}")
    with open(OUT / "analytics.json", "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"population: rows_raw {population['rows_raw']}, after exclusions {population['rows_after_exclusions']}, "
          f"total_gbp {population['total_gbp']}, months {mc}, {population['date_min']}..{population['date_max']}")
    for k, v in tests.items():
        if v.get("skipped"):
            print(f"{k}: SKIPPED ({v['reason']})")
    for t in thresholds:
        e = tc[tkey(t["value"])]
        print(f"threshold_clustering.{tkey(t['value'])}: payments {e['payments']} gbp {e['gbp']} comparator {e['comparator_payments']}")
    print(f"split_purchases: windows {sp['windows']} gbp {sp['gbp']}; general_procurement {sp['general_procurement']}; "
          f"placements {sp['care_or_education_placement']}")
    hvt = tests["high_value_suppliers"]
    print(f"high_value_suppliers: suppliers {hvt.get('suppliers')} total_gbp {hvt.get('total_gbp')}")
    if "suppliers_tested" in tests["off_contract"]:
        print(f"off_contract: tested {tests['off_contract']['suppliers_tested']} matching {matching}")
    print(f"duplicates: same_timestamp {du['same_timestamp']}; different_time {du['different_time']}")
    if not tests["expired_notice_spend"].get("skipped"):
        e = tests["expired_notice_spend"]
        print(f"expired_notice_spend: suppliers {e['suppliers']} total_gbp {e['total_gbp']}")
    if not tests["spend_vs_award"].get("skipped"):
        e = tests["spend_vs_award"]
        print(f"spend_vs_award: compared {e['suppliers_compared']} flagged {e['flagged']} (no dates {e['skipped_no_dates']})")
    print("wrote outputs/analytics.json")


if __name__ == "__main__":
    main()
