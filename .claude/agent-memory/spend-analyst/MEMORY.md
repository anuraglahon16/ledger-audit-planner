# spend-analyst memory

How-to lessons this agent keeps between runs: input quirks, pitfalls and their fixes, method notes the auditor gave.
Never figures, supplier names, findings or ratings (SPEC.md §19). Keep under 150 lines.

## Input quirks
- Spend header row varies per workbook (row 1 in some, row 2 in others): read header=None, find first cell == "Service".
- `Expenditure category` has some nulls; not a stop column (only Date, Net amount, Supplier name are). fillna("") before tagging.
- `Date` arrives as datetime in the xlsx (not text); still keep the M/D/Y text fallback.
- contracts.csv has multi-line quoted fields: `wc -l` overstates rows; count with pandas.
- Organisation Name spellings differ in case and in "Council" suffix; filter on upper() contains "WEST BERKSHIRE".
- Supplier column packs blocks `[Name|Addr|RefType|Ref|SME|VCSE]`; parse with regex `\[([^\]]*)\]`.

## Pitfalls and fixes
- Tag regex: a `\bSEND\b` keyword (not in the brief) pulls SEN transport into placements; the brief lists only "SEN".
- Social-care "Third Party Payments | Private Contractors" rows carry no placement keyword; without a narrow pattern
  they flood general_procurement. A logged pattern tags them as placements; state it in limitations so the auditor can reverse it.
- "Other agencies" narrative is not agency staff: use `\bagency\b` (word boundary), not `agenc`.
- Pension supplier regex does not catch the pension-fund administering authority (a council); it falls under inter_authority.
- 0.9T / 1.1T in floats are inexact: do band edges in integer pence (tp*9//10).
- Windows: rules.json holds curly quotes; open() defaults to cp1252 and fails. Use encoding='utf-8' (or set PYTHONUTF8=1) in one-liners.
- The £500,000 bound: low-bound rules (exclusive) and "less than" high-bound rules disagree; low-bound reading governs; log it.

## Method notes (auditor)
- Competition-triggering = a rule citing T requires quotes/tenders from more than one source (2026-11-29).
- Publication threshold = lowest numeric threshold of a rule whose action mentions "contract notice".
- Extension / variation rules are found by text in `condition`, never typed IDs.
