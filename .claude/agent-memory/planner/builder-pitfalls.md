---
name: builder-pitfalls
description: build_pack.py behaviours that cause failures or surprises when writing audit-plan.json (rule coverage, exclude_drawn_in, where matching)
metadata:
  type: feedback
---

- Rules cited only in memo text (`[rule:CPR-NN]`) do NOT count for coverage; the trace check counts ratings, control cites and test cites only. A rule mentioned only in the memo must also go in a control/test cite or in `rules_not_tested`.
- `exclude_drawn_in` excludes whole SUPPLIERS (when the source has `supplier_norm`) as well as row ids, so it can shrink a small population a lot. Check the "(only N available)" note in audit-program.md after each build.
- `where` matches strings and numbers both ways, so `{"flag": "True"}` and `{"threshold": 25000.0}` work; lists act as OR.
- Some supplier-level sources have no tag column (no `dominant_tag`): say so in the test step instead of silently skipping the general-procurement filter.
- Compute the uncited rule set with a snippet over risk-ratings.json `risks` plus the plan's cites before the first build; group the rest honestly.
- Pre-flight `run_checks.py` before PACK READY v1 shows trace FAIL "challenges.md missing" — expected (challenger's file); tell QA rather than "fixing" it.

- The literal-figure check catches officer titles written with a three-digit statute number and a dot in test steps (one rebuild failed on it). Name the role in words, or point to the rule that names it.
- Challenger rightly rejected: exclusions applied only within a risk while the memo claimed "each payment examined once" (chain exclude_drawn_in across risks in file order); a control restating a rule's duty beyond its text (cite the rule only for the element it actually covers; say "the Rules name no owner" when true); a pass condition of "record exists" (state the required count/notice); waiver pass conditions with no check that the waiver itself is valid; split windows dominated by one supplier (use distinct_by supplier_norm).
- Placeholders resolve only against analytics.json. Pack counts (tests, transactions) cannot be placeholders in the memo, so never type them by hand.

- Rule IDs are renumbered whenever rules.json is re-extracted. Never reuse an old audit-plan.json's cites: re-map every control/test cite from the current rules.json (clause + required_action) and recompute rules_not_tested.
- A small, high-band window population (Key Decision band) shares suppliers with the largest split windows; if its risk comes after the split-purchase risk, supplier-level exclusion empties it. Put that risk first in file order and let the split test examine those windows "with no further payments pulled".
- Supplier exclusion can shrink a later rows test to a couple of items; add a "no further payments pulled" sentence covering the excluded suppliers' payments so the population is still tested.
- Placement-tagged sources: case notes hold personal data; say "under the council's data protection arrangements, no personal details in working papers" in the step.

- The builder supports `where_not_match` {column: regex, case-insensitive}; use it on `supplier_names` to drop other-council payees the inter-authority filter missed (abbreviated forms). Keep the regex narrow: broad words match non-authorities.
- Supplier-level exclusion can hide the largest duplicate candidate groups. Dropping cross-risk exclusion on one test is fine only after a snippet over samples/*.csv shows 0 duplicated row_id; then state the exception in the memo's "vouched once" sentence.
- Challenger rightly asked for: pass conditions that require every condition the rule quote names (for example, the recommendation and the Call-In/Forward Plan for a Key Decision); naming the exact earlier test IDs whenever a step says "suppliers an earlier test drew"; and for keyword-tagged placements, a first step confirming that the service is one of the exempt services, with a fallback to the App B route.
- A rule cited only by a rating counts for coverage, but the challenger may still ask for it to be tested if the rating's impact rests on it.

- Windows/PowerShell: never put `$` paths inside `python -c "..."`. Escaping with a backslash leaves a literal `\$` in the JSON (the builder then fails with "metric path not found"). Write a script to the scratchpad and run that instead.
- The builder's Scope table copies the auditor's gate comments verbatim. If the auditor typed a figure there, check_numbers fails on the memo, and nothing in audit-plan.json can fix it. Tell QA it is an input issue (auditor-comments.md). Never paraphrase or patch it.
- When the auditor amends a risk to add a separate sample (another tag), add it as a new later test in the same risk with the full exclude_drawn_in chain, then add the new test ID to every later test's exclude list and its "already drew" step text.
- Changing an earlier recipe (for example adding distinct_by) shifts which suppliers later tests exclude. Write every "no further payments pulled" step to cover suppliers drawn in ANY earlier test (list them all), not just the one that happened to overlap at the time. The challenger rightly caught a narrow one.
- Waiver pass conditions: record which clause granted the waiver (the Executive Director/Chief Executive exception clause vs the Monitoring Officer/S151 clause). The Rules conflict here, so a waiver under the first is a point for the auditor, not an automatic pass or fail.
- In a new team run, a teammate's name can resolve to a new agent ref. Re-send with the ref the error shows.

**Why:** these cost a rebuild cycle on a past run.
**How to apply:** check each before the first build_pack run.
