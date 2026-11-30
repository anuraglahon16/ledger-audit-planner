"""clean.py: spend workbooks + contracts.csv -> analytics-full/{spend-clean,spend-excluded,notices-clean}.csv, cleaning-log.json.

Stops (raises) on missing or malformed input. Prints short summaries only.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ledger_common import DATA, FULL, EXPECTED_COLUMNS, supplier_norm, load_rules  # noqa: E402

SHEET = "Data to publish"

# ---- Regexes (case-insensitive), kept in one place and written to the log ----
EXCLUSION_RES = {
    "redacted": r"^\s*REDACTED\s*$",
    "pension_statutory": r"LGPS|PENSION|SUPERANNUATION",
    "inter_authority": r"\bCOUNCILS?\b|\bROYAL BOROUGH OF\b|\bMETROPOLITAN BOROUGH\b|\bCOUNTY COUNCIL\b|\bBOROUGH COUNCIL\b|\bDISTRICT COUNCIL\b",
}
EXCLUSION_REASONS = {
    "redacted": "Supplier published as 'Redacted': one label covers many payees, so these rows can never be used in a supplier-level test.",
    "pension_statutory": "Pension / statutory contributions (LGPS, pension, superannuation): not a procurement.",
    "inter_authority": "Payments to other public authorities (word-boundary council / borough regex): not a procurement from the market.",
}
TAG_RES = {  # first match wins, on Service + Expenditure category + Narrative
    "care_or_education_placement": r"placement|residential|nursing|care home|home care|supported living|foster|\bSEN\b|independent school|respite|direct payment|provision care|Social Care \| Third Party Payments \| Private Contractors",
    "grant": r"grant|donation|subsidy",
    "agency_staff": r"\bagency\b|interim|locum|temporary staff",
    "premises_non_procurement": r"\brents?\b|\brates\b|business rates|utilit|service charge|\blease",
}
DEFAULT_TAG = "general_procurement"


def fail(msg):
    raise SystemExit(f"STOP: {msg}")


def read_workbook(path: Path):
    try:
        raw = pd.read_excel(path, sheet_name=SHEET, header=None)
    except ValueError as e:
        fail(f"{path.name} has no sheet '{SHEET}' ({e})")
    hits = raw.index[raw[0].astype(str).str.strip() == "Service"].tolist()
    if not hits:
        fail(f"{path.name}: no header row whose first cell is 'Service'")
    h = hits[0]
    df = pd.read_excel(path, sheet_name=SHEET, header=h)
    cols = [str(c).strip() for c in df.columns]
    if cols != EXPECTED_COLUMNS:
        fail(f"{path.name}: columns {cols} differ from expected {EXPECTED_COLUMNS}")
    df.columns = cols
    df = df.dropna(how="all").copy()
    header_sheet_row = h + 1  # 1-based Excel row of the header
    df["source_file"] = path.name
    df["sheet_row"] = header_sheet_row + 1 + df.index.to_numpy()  # index is 0-based position after header
    df["row_id"] = df["source_file"] + ":" + df["sheet_row"].astype(str)
    # dates
    if not pd.api.types.is_datetime64_any_dtype(df["Date"]):
        parsed = pd.to_datetime(df["Date"], format="%m/%d/%Y", errors="coerce")
        alt = pd.to_datetime(df["Date"], format="%m/%d/%Y %H:%M:%S", errors="coerce")
        parsed = parsed.fillna(alt)
        bad = df.loc[parsed.isna() & df["Date"].notna(), "row_id"].tolist()
        if bad:
            fail(f"{path.name}: unparseable Date (M/D/Y expected) at {bad[:20]}")
        df["Date"] = parsed
    return df, header_sheet_row


def main():
    load_rules()  # rules.json must exist even for cleaning (stop condition)
    FULL.mkdir(parents=True, exist_ok=True)
    files = sorted((DATA / "spend").glob("*.xlsx"))
    if not files:
        fail("no spend workbooks in data/spend/")
    log = {"workbooks": {}, "regexes": {"exclusions": EXCLUSION_RES, "tags": TAG_RES}}
    frames = []
    for f in files:
        df, hrow = read_workbook(f)
        frames.append(df)
        log["workbooks"][f.name] = {
            "header_row_found": int(hrow), "rows": int(len(df)),
            "gbp": round(float(df["Net amount"].sum()), 2),
            "date_min": str(df["Date"].min()), "date_max": str(df["Date"].max()),
        }
        print(f"{f.name}: header row {hrow}, rows {len(df)}")
    d = pd.concat(frames, ignore_index=True)
    for col in ["Date", "Net amount", "Supplier name"]:
        bad = d.loc[d[col].isna() | (d[col].astype(str).str.strip() == ""), "row_id"].tolist()
        if bad:
            fail(f"null {col} at rows {bad[:50]} ({len(bad)} rows)")
    if not pd.api.types.is_numeric_dtype(d["Net amount"]):
        fail("Net amount is not numeric")
    d["pay_date"] = d["Date"].dt.date.astype(str)
    d["supplier_norm"] = d["Supplier name"].map(supplier_norm)
    text = (d["Service"].fillna("") + " | " + d["Expenditure category"].fillna("") + " | " + d["Narrative"].fillna(""))
    d["tag"] = DEFAULT_TAG
    assigned = pd.Series(False, index=d.index)
    for tag, rx in TAG_RES.items():
        m = text.str.contains(rx, flags=re.I, regex=True) & ~assigned
        d.loc[m, "tag"] = tag
        assigned |= m
    d["exclusion"] = ""
    for cat, rx in EXCLUSION_RES.items():
        m = d["Supplier name"].astype(str).str.contains(rx, flags=re.I, regex=True) & (d["exclusion"] == "")
        d.loc[m, "exclusion"] = cat
    log["exclusions"] = {}
    for cat in EXCLUSION_RES:
        sub = d[d["exclusion"] == cat]
        log["exclusions"][cat] = {"rows": int(len(sub)), "gbp": round(float(sub["Net amount"].sum()), 2),
                                  "reason": EXCLUSION_REASONS[cat], "regex": EXCLUSION_RES[cat]}
        print(f"excluded {cat}: rows {len(sub)}, gbp {round(float(sub['Net amount'].sum()), 2)}")
    ia = d[d["exclusion"] == "inter_authority"]["Supplier name"].value_counts().head(20)
    print("top inter_authority payees (check):")
    print(ia.to_string())
    log["inter_authority_top20"] = {k: int(v) for k, v in ia.items()}
    cols = ["row_id", "source_file", "sheet_row", "pay_date", "Date", "Service", "Expenditure category",
            "Narrative", "Net amount", "Supplier name", "supplier_norm", "tag"]
    clean = d[d["exclusion"] == ""][cols]
    excl = d[d["exclusion"] != ""][cols + ["exclusion"]]
    clean.to_csv(FULL / "spend-clean.csv", index=False)
    excl.to_csv(FULL / "spend-excluded.csv", index=False)
    log["rows_raw"] = int(len(d))
    log["rows_clean"] = int(len(clean))
    log["tags"] = {t: {"rows": int((clean["tag"] == t).sum()),
                       "gbp": round(float(clean.loc[clean["tag"] == t, "Net amount"].sum()), 2)}
                   for t in list(TAG_RES) + [DEFAULT_TAG]}
    print("tags:", {t: v["rows"] for t, v in log["tags"].items()})
    window_start = pd.to_datetime(d["pay_date"]).min()
    window_end = pd.to_datetime(d["pay_date"]).max()
    log["spend_window"] = {"start": str(window_start.date()), "end": str(window_end.date())}

    # ---- contracts.csv (optional) ----
    cpath = DATA / "contracts.csv"
    nlog = {"contracts_present": cpath.exists()}
    if cpath.exists():
        c = pd.read_csv(cpath, dtype=str, keep_default_na=False)
        nlog["rows_loaded"] = int(len(c))
        warnings = []
        if len(c) == 1000:
            warnings.append("contracts.csv has exactly 1,000 rows: the Contracts Finder export may be capped.")
        orgu = c["Organisation Name"].str.upper()
        keep = orgu.str.contains("WEST BERKSHIRE", regex=False)
        nlog["organisation_spellings"] = {k: int(v) for k, v in c.loc[keep, "Organisation Name"].value_counts().items()}
        nlog["organisation_filter"] = "Organisation Name uppercased contains 'WEST BERKSHIRE'"
        c = c[keep].copy()
        nlog["rows_kept_council"] = int(len(c))
        supcol = [x for x in c.columns if x.startswith("Supplier [")]
        if len(supcol) != 1:
            fail(f"contracts.csv: expected one column starting 'Supplier [', found {supcol}")
        supcol = supcol[0]
        for need in ["Notice Identifier", "Contract start date", "Contract end date", "Awarded Value", "Published Date"]:
            if need not in c.columns:
                fail(f"contracts.csv: missing column '{need}'")
        c["start_date"] = pd.to_datetime(c["Contract start date"].str.strip(), format="%d/%m/%Y", errors="coerce")
        c["end_date"] = pd.to_datetime(c["Contract end date"].str.strip(), format="%d/%m/%Y", errors="coerce")
        badd = c.loc[(c["Contract end date"].str.strip() != "") & c["end_date"].isna(), "Notice Identifier"].tolist()
        if badd:
            fail(f"contracts.csv: unparseable D/M/Y end dates for notices {badd[:10]}")
        pub_year = pd.to_datetime(c["Published Date"], errors="coerce", utc=True).dt.year
        yc = pub_year.value_counts().sort_index()
        nlog["notices_per_published_year"] = {str(int(k)): int(v) for k, v in yc.items()}
        if len(yc) > 2:
            med = float(yc.iloc[:-1].median())  # the latest year may be partial
            thin = [str(int(y)) for y, n in yc.iloc[:-1].items() if n < 0.5 * med]
            if thin:
                warnings.append(f"Published year(s) {thin} look thin relative to other years: the export may be capped or incomplete.")
        rows = []
        for _, r in c.iterrows():
            blocks = re.findall(r"\[([^\]]*)\]", r[supcol] or "")
            for b in blocks:
                el = b.split("|")
                name = el[0].strip() if el else ""
                if not name:
                    continue
                ch = el[3].strip() if len(el) > 3 and len(el) > 2 and el[2].strip() == "COMPANIES_HOUSE" else ""
                rows.append({"notice_id": r["Notice Identifier"], "title": r.get("Title", ""),
                             "supplier_name": name, "supplier_norm": supplier_norm(name), "companies_house": ch,
                             "n_suppliers_on_notice": len([x for x in blocks if x.split("|")[0].strip()]),
                             "awarded_value": float(r["Awarded Value"] or 0),
                             "start_date": r["start_date"].date() if pd.notna(r["start_date"]) else "",
                             "end_date": r["end_date"].date() if pd.notna(r["end_date"]) else ""})
        n = pd.DataFrame(rows)
        n["active_in_window"] = n["end_date"].map(lambda x: x == "" or pd.Timestamp(x) >= window_start)
        n["expired_before_window"] = ~n["active_in_window"]
        n.to_csv(FULL / "notices-clean.csv", index=False)
        nlog["notice_supplier_rows"] = int(len(n))
        nlog["notices_active_in_window"] = int(n.loc[n["active_in_window"], "notice_id"].nunique())
        nlog["notices_expired_before_window"] = int(n.loc[~n["active_in_window"], "notice_id"].nunique())
        nlog["active_filter"] = f"contract end date on or after the spend window start ({window_start.date()}) or blank"
        nlog["warnings"] = warnings
        print(f"contracts: loaded {nlog['rows_loaded']}, council rows {nlog['rows_kept_council']}, "
              f"notice-supplier rows {len(n)}, spellings {nlog['organisation_spellings']}, warnings {warnings}")
    log["notices"] = nlog
    with open(FULL / "cleaning-log.json", "w") as fh:
        json.dump(log, fh, indent=1, default=str)
    print("wrote spend-clean.csv, spend-excluded.csv, notices-clean.csv, cleaning-log.json")


if __name__ == "__main__":
    main()
