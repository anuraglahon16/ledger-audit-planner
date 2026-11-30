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

**Why:** these cost a rebuild cycle on a past run.
**How to apply:** check each before the first build_pack run.
