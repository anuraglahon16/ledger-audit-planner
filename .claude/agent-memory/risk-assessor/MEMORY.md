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
- The corporate-register discrepancy's `D-` id can change between history builds: find it by its description each run, never reuse an old id.
- Read metric values with a path getter that drops only the leading `$` (split on '.' and skip index 0), or every lookup misses.
## Re-run lessons
- If the caller says "first pass" but auditor-comments.md already holds decisions from an earlier build, the builder preserves them and fails ("no `revision` block", "decision ignored"). Don't clear them (auditor's cells) and don't apply them unasked: stop and ask the caller/auditor whether to treat it as a re-run or have the auditor clear the table.
- A scope-only amend: flip `recommend_in_scope`, add `auditor_override: true`, prepend `Auditor amendment: "<operative words quoted>".` to a justification keeping its citations, and drop the "Can wait" wording from `proposed_focus`; add `revision`. Passed first build.
- A score-plus-scope amend: change only the named score and its justification (quote the full comment, which may contain the score digits; no "literal figure" warning resulted), set `recommend_in_scope`/`auditor_override`, keep the other dimension and `sample_source` untouched. Passed first build.
- When an auditor comment carries accusatory words, quote only its operative instruction verbatim in the JSON; the full comment already shows in the register's decisions table.
- The builder preserves the auditor's Decision/Comment/Reviewer/Date on rebuild; budget/scope-fit comments are not the risk-assessor's to act on (no budget field in the ratings contract): report them for the planner.
- A focus-only amend whose comment contains a typed figure: quote only the figure-free operative sentences (separate quoted fragments are fine), keep scores, set `auditor_override`, rewrite `proposed_focus`, and cite the nearest real metric for the new sub-population (e.g. a `by_dominant_tag.<tag>.suppliers` count) without claiming a cross-tab no metric holds. `sample_source` is one string: name the file once and describe the separate samples in the focus. Passed first build.
- An amend already applied in an earlier revision stays in `revision.changed`; leave the risk untouched on later revisions.
- A general comment about the register-threshold `D-` reading is applied in `scale.register_threshold_note` (words like "Figure 4"/"Table 4" raised no warning; no band digits typed).
- Excluded-themes list may be empty when every theme has a rule or metric; rule-only themes go in as base 2 with "not observable in published spend; tested from council records".
