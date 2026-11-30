# risk-assessor memory

How-to lessons this agent keeps between runs: input quirks, pitfalls and their fixes, method notes the auditor gave.
Never figures, supplier names, findings or ratings (SPEC.md §19). Keep under 150 lines.

## Input quirks
- history.json audits use `audit_title` and `procurement_relevance` (not `title`); print those to judge whether an adverse audit is the same theme before applying the uplift.
- analytics.json sample file names come from `file`/`files` under each test (paths like `outputs/analytics-full/x.csv`); `sample_source` takes only the base name.
- The clustering test's general-procurement count lives under `t_<threshold>.tag_split.general_procurement`, and split purchases have per-threshold `general_procurement_windows`; both are scalars and cite cleanly.

## Writing pitfalls (all passed the builder first time when followed)
- Population limitation: don't type the publication threshold or source file names (they hold digits); say "published payment files above the publication threshold".
- A financial impact level needs a value read against the impact descriptor: print that one path, compare, and cite it with a placeholder; never type it.
## Re-run lessons
- A scope-only amend: flip `recommend_in_scope`, add `auditor_override: true`, prepend `Auditor amendment: "<operative words quoted>".` to a justification keeping its citations, and drop the "Can wait" wording from `proposed_focus`; add `revision`. Passed first build.
- When an auditor comment carries accusatory words, quote only its operative instruction verbatim in the JSON; the full comment already shows in the register's decisions table.
- The builder preserves the auditor's Decision/Comment/Reviewer/Date on rebuild; budget/scope-fit comments are not the risk-assessor's to act on (no budget field in the ratings contract): report them for the planner.
- Excluded-themes list may be empty when every theme has a rule or metric; rule-only themes go in as base 2 with "not observable in published spend; tested from council records".
