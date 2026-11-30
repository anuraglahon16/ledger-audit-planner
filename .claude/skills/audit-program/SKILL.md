---
name: audit-program
description: The method for turning the auditor's approved, in-scope risks into outputs/audit-plan.json (objectives, controls, test steps, sample recipes, PBC requests and memo text, all cited), which build_pack.py renders into the planning memo, the risk-control matrix, the audit programme and the drawn samples. Loaded by the planner teammate.
---

# audit-program

The pack is what an auditor carries into fieldwork. For each approved risk it gives the control
the Rules require, the test that shows whether the control worked, and the payments to pull.
You **judge**: which control, which test, which recipe. `build_pack.py` (in this folder) checks
the gate, draws every sample, verifies every payment, checks rule coverage and renders the
pack. Requirements: SPEC.md §13. Shape: `contract/audit-plan.schema.json`. Sample sources:
`contract/files.md`. **You never type a row ID, a supplier name or a figure.**

Use `.venv/bin/python` (Windows `.venv\Scripts\python`).

## 1. Gate first

```
.venv/bin/python .claude/skills/audit-program/build_pack.py --gate
```

If it fails, **stop**: nothing is planned. Report what it says is undecided. When it passes, it
prints the approved, in-scope risks. Plan **exactly** those: no more, no fewer. Rating and
scope belong to the auditor. You never add, drop or re-rate a risk.

## 2. Read the inputs (summaries only)

- `outputs/risk-register.md` (the Summary table: score, matrix label, band) and
  `outputs/risk-ratings.json` (each risk's `proposed_focus`, `evidence` and `sample_source`).
- `outputs/auditor-comments.md`: honour every amend comment (for example "change focus to …").
- `outputs/rules.json`, for the rule that defines each control (`required_action`, `approver`).
- `outputs/analytics.json`, for metric paths to cite and placeholders.
- `outputs/analytics-full/`: **file names and headers only**: `head -3 <file>`, never more.
  Check a column exists before you use it in a recipe.

## 3. Per risk

```
{"id": "R-NN",
 "objective": "To confirm that <the control> operated for <population> during the period.",
 "controls": [{"id": "C-NN.1", "control": "<what the Rules require, as a control>",
               "cites": ["rule:CPR-NN"], "owner": "<role named in the rule, if any>"}],
 "tests": [{"id": "T-NN.1", "control": "C-NN.1",
            "step": "Obtain <record>; compare <x> with <y>; pass if <condition>.",
            "evidence": "<the documents to inspect>",
            "cites": ["rule:CPR-NN", "metric:$.tests.<test>.<scalar>"],
            "sample": {…recipe…},
            "pbc": ["<document the council must provide>", …]}]}
```

- `NN` matches the risk number (R-03 → C-03.1, T-03.1).
- **Controls:** each cites at least one rule. `owner` is the role the rule names (its
  `approver`, or the officer its quote assigns the duty to). Leave it out when the Rules name
  nobody. Two or three controls per risk is typical: the authorisation, the procedure, the record.
- **Tests:** each is tied to a control, and every control has at least one test. The `step`
  says what to obtain, what to compare, and what a **pass** looks like. `cites` holds the rule
  plus the metric the risk rests on (from the rating's evidence), where there is one.
- **Indicator language:** tests check controls. Nothing says a supplier, officer or service did
  wrong. A missing contract notice is "check the council's contract register", never evidence.

## 4. Sample recipes, never lists

The builder draws the sample deterministically from a file in `outputs/analytics-full/`:

| kind | source has | use for |
|---|---|---|
| `rows` | a `row_id` column (`threshold-clustering.csv`, `split-purchases-rows.csv`, `duplicates-rows.csv`, `spend-clean.csv`) | individual payments |
| `groups` | a `row_ids` list column (`split-purchases-windows.csv`, `duplicates-groups.csv`) | windows and groups; set `ids_column`, and optionally `per_group_n` |
| `suppliers` | supplier-level rows with `supplier_norm` (`high-value-suppliers.csv`, `expired-notice-spend.csv`, `spend-vs-award.csv`) | the builder pulls that supplier's payments, largest first; set `per_group_n` |
| `none` | – | document or enquiry tests: add a `note` saying what is examined instead |

- **Size by score** (read the score in the register's Summary table): `n: 10` when the risk's
  score is 9 or more, `n: 5` when it is below 9. When fewer exist, the builder takes them all
  and says so. For `groups` and `suppliers`, keep `per_group_n` small (2–3) so the sample stays
  reviewable.
- **Filter to general procurement** unless the risk is about placements: `"where": {"tag":
  "general_procurement"}` on row files, or `"where": {"dominant_tag": "general_procurement"}` on
  group and supplier files (check the column name with `head -3`). For a placements risk,
  filter to `care_or_education_placement` instead.
- **Order:** `order_by` the column that ranks exposure (`Net amount`, `window_total`,
  `annualised_estimate`, `ratio`), with `descending: true`.
- **No double-pulling:** when two tests draw from overlapping populations, give the later test
  `"exclude_drawn_in": ["T-NN.1"]`. The excluded test must come **earlier in the file**.
- Filter values (`where`, `where_min`, `where_max`) and `n` / `per_group_n` are the only digits
  you may put in a recipe. Take a threshold value used in `where` from the file's own
  `threshold` column values, as shown by `head -3`.
- A recipe that yields no transactions is a failure. Loosen the filter honestly (for example,
  drop the tag filter and say so in the step), or use `kind: none` with a note.

## 5. PBC (prepared by client) requests

Per test, list the documents the council must provide: the quotes or tender record, the
Procurement Portal invitation log, the contract notice or contract register entry, the waiver
or exception report and its approval, the delegated-decision record, the case-note record of
the choice of provider, purchase orders and invoices for the sampled payments. Write each as a short
noun phrase. The builder merges them into the PBC list.

## 6. Account for every rule

Every rule in `rules.json` must be cited by a risk rating, a control or a test, **or** be
listed in `rules_not_tested` under an honest reason.
- Compute the uncited set with a Python snippet: all rule_ids, minus those cited anywhere in
  `risk-ratings.json` risks, minus those in your plan's `cites`.
- **List in `rules_not_tested` only rules that are cited nowhere else.** Never list a rule that
  a rating, control or test already cites. Every group must carry a real reason and at least one rule.
- Group them by honest reason, for example "sealing, signature and Counsel: governance controls
  outside this procurement audit's scope", "contract drafting clauses: tested in a contract
  management audit", "statutory thresholds not supplied by the auditor, so above-Threshold
  routes cannot be sampled", "exemption routes not observable in published data". Never
  write "not relevant" without saying why.

## 7. The memo

`memo.purpose`, `memo.background`, `memo.approach` and `memo.limitations` are each a list of short
paragraphs, under 900 words of your own text in total.
- **No literal figures at all**: no £ amounts and no number of three or more digits (that
  includes years). The builder **fails** them. Use `{{$.path}}` placeholders from analytics.json
  (for example `{{$.population.rows_after_exclusions}}`, `{{$.population.date_min}}`) and cite
  rules as `[rule:CPR-NN]`.
- Purpose: what the audit covers, in indicator language. Background: the Rules, the data
  used, and the auditor's gate. Approach: risk-based, control-led, with samples drawn by
  recipe from the published payments. Limitations: payments over the £500 floor only (write
  "the published payments" instead of the figure), the null statutory thresholds, Contracts
  Finder only holding notices above its threshold, redacted payees, and the history gaps.
- The builder writes the Scope, Rules coverage and sign-off sections itself.

## 8. Build and fix until clean

```
.venv/bin/python .claude/skills/audit-program/build_pack.py
```

Repeat until `failures: 0`. Fix every failure **in `audit-plan.json`**. Never edit a rendered file
(`planning-memo.md`, `risk-control-matrix.md`, `audit-program.md`, `samples/`,
`pack-figures.json`), the builder or the checks. Then run `.venv/bin/python
scripts/checks/run_checks.py` yourself, as a pre-flight before announcing the pack.

## 9. Not this skill's job

Rating, scoping or re-scoring risks (the auditor's, via the gate); challenging the plan (the
challenger's); passing the pack (QA's checks); editing the register, the decisions, the inputs
or anything in `data/`.
