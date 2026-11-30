---
name: risk-assessment
description: The method for rating procurement audit risks. It turns outputs/rules.json, analytics.json and history.json into outputs/risk-ratings.json (judgements and citations only), which build_register.py renders into the risk register and the auditor's decision template. Loaded by the risk-assessor sub-agent, both to open the gate and to apply the auditor's decisions after it.
---

# risk-assessment

This is the method that makes two runs on the same evidence produce the same register. You
**judge and cite**. `build_register.py` (in this folder) resolves every citation, fills every
figure, computes every score, matrix label and band, and renders the register. Requirements:
SPEC.md §9. Shape: `contract/risk-ratings.schema.json`.

## 1. Inputs and outputs

- **Read:** `outputs/rules.json`, `outputs/analytics.json` and `outputs/history.json`, which are
  summaries only. Never read `data/` or `outputs/analytics-full/`. If any of the three files
  is missing or does not parse, **stop** and report which one.
- **Write:** `outputs/risk-ratings.json`, and nothing else.
- **Rendered only by the builder:** `outputs/risk-register.md` and `outputs/auditor-comments.md`.
  Never edit them. The auditor alone writes the Decision and Comment cells and the
  `Reviewer:` / `Date:` lines.

Use `.venv/bin/python` (Windows `.venv\Scripts\python`).

## 2. Find what you can cite (do this first)

List the citable things with one Python snippet:
- the **metric paths**: every scalar leaf under `$.tests` and `$.population` in analytics.json,
  printed as `$.a.b.c` paths with **no values**. Skip `top20` lists and `parameters`, and never
  print whole lists;
- which tests ran and which were skipped (`$.skipped`);
- the `rule_id`s, with clause, type and a few words of each `required_action`;
- the history IDs: `AUD-` (with opinion), `RT-`, `D-`, the gap `item` slugs, and whether
  `scoring_method.usable`.

To read a value you need for judgement, such as whether a count is zero, print **that one
path**. Never print whole objects.

## 3. The citation rule

Every `likelihood.justification` and `impact.justification` is one sentence with **at least
one resolvable citation**:
- `[rule:CPR-NN]`: a rule_id that exists;
- `[metric:$.path]`: a path to a **scalar** in analytics.json, never a dict or a list;
- `[history:ID]`: `AUD-NN`, `RT-NN`, `D-NN`, a gap's `item`, or `scoring_method`.

A justification without one makes the builder **drop the risk** ("Excluded by validation").
**Never weaken a citation to make it resolve**, for example by citing a generic metric that does not
support the sentence. If the evidence for a claim cannot be cited, remove the claim. Every
`evidence` entry is `{"cite": "rule:CPR-NN" | "metric:$.path" | "history:ID", "label": "…"}`,
with no square brackets inside `cite`.

## 4. No typed figures

No number from the data is ever typed: no £, no counts, no percentages. Write a figure as a
`{{$.path}}` placeholder (for example "{{$.tests.split_purchases.general_procurement.windows}}
windows"), and the builder fills it in. The only digits you write are scores (1–5) and the
digits inside rule and history IDs. Do not write years, threshold amounts or clause numbers in prose
either: cite `[rule:…]` instead. Statements stay qualitative and carry no figures at all.

## 5. The scale

- When `history.json → scoring_method.usable` is `true`: set `"scale": {"source": "council"}`.
  Likelihood and impact are each 1–5 on the council's own scales (read the labels and
  descriptors from history.json). The builder reads the score and label from the council's
  matrix. Add a `register_threshold_note` when history records a discrepancy about the
  corporate-register threshold, citing the `D-` id in words (for example: "The strategy states
  the corporate-register threshold two ways (see history D-01); the register marks the Figure 4
  reading.").
- Otherwise use `"scale": {"source": "fallback"}`: likelihood and impact 1–5, Very low … Very high.
  The builder states this in the header.

You never multiply L × I. The builder does.

## 6. Likelihood rubric (apply in order, then the uplift)

Choose the **base** likelihood from the evidence that exists, by reading values, not by calculating:

| Base | When |
|---|---|
| 1 | The relevant test ran and flagged nothing (its headline count is zero), and no gap or discrepancy touches the control. |
| 2 | The data cannot see this control (a rule-only risk), **or** the test flagged items only in exempt or non-procurement tags (placements, grants, premises). |
| 3 | A test flagged items in `general_procurement` (a non-zero headline count), as **one** indicator. Or the data cannot see the control, but a gap or discrepancy in history shows the evidence for it is missing or contradictory. |
| 4 | A test flagged items in `general_procurement` **and** a second independent indicator points the same way: another test, or a gap or discrepancy about the same control. |

Then the **repeat-finding uplift**: add **+1** when a cited history audit on the same theme
records an adverse opinion (Limited, Weak, Unsatisfactory or No assurance, as printed). Set
`"repeat_finding": {"applied": true, "history_id": "AUD-NN", "note": "…why this audit is the same theme…"}`.
The builder checks that the opinion is adverse. Otherwise use `{"applied": false, "history_id": null, "note": null}`.
**5 is reachable only through the uplift**: the data shows the pattern **and** history is
adverse. Cap at 5. Never apply the uplift for an audit on a different subject just because its
opinion is adverse.

Write the justification so a reader can see which row of the rubric applied, for example:
"Base 3: the split-purchase test flags {{$.tests.split_purchases.general_procurement.windows}}
windows in general procurement [metric:$.tests.split_purchases.general_procurement.windows]
against the quotation rule [rule:CPR-NN]."

## 7. Impact

Apply the council's impact table (history.json `impact_scale`) to the **plausible consequence
if the control fails**, and name the driving column in `impact.column`:
- `compliance`: a breach of the Rules or of procurement legislation (advertising, tendering,
  approvals, Key Decisions). Above-Threshold legislation exposure (challenge, ineffectiveness)
  generally sits higher than an internal Rules breach below the Threshold, and a record-keeping
  failure sits lower.
- `financial`: money lost or overpaid (duplicate payments, spend above award, poor value).
  Choose the level from the descriptor wording; **never compute a percentage of the budget**.
- `reputation`: public or regulator criticism is the main consequence.

Read the descriptor of the level you choose. The justification cites the rule or metric that
defines the consequence. Keep impact independent of likelihood.

## 8. Themes to consider (each one either becomes a risk or goes in `excluded` with a reason)

1. Quotes and tenders at the thresholds (threshold clustering).
2. Split purchases below competition thresholds (the anti-avoidance rule).
3. High-value suppliers without evidence of a compliant award (`off_contract`, which is a prompt to
   check the register, never evidence of off-contract spend).
4. Spend with suppliers whose every notice has expired (extensions, App C).
5. Spend above the awarded value (variations, App C).
6. Duplicate payments.
7. Care and education placements and their exemption: the record of the reasons for the
   choice of provider.
8. Waivers and exceptions (approvals at each band, written exception reports).
9. Key Decision and delegated-authority approvals at the higher bands (App A).
10. Grants (tagged in the data; check whether any grant is really a procurement).

A theme the data cannot see (waivers, approvals, case-note records) may still be a risk **on a
rule alone**. It then uses base 2 or 3 per the rubric, and its statement says that the data
cannot see it ("not observable in published spend; tested from council records"). A theme
with no rule, no metric and no history to cite goes in `excluded` with the reason.

## 9. Each risk

```
{"id": "R-01", "title": "<short, neutral>", "theme": "<theme above>",
 "statement": "<indicator language, no figures, no supplier/officer/service named>",
 "likelihood": {"score": 3, "justification": "<one sentence + citation(s)>"},
 "impact": {"score": 4, "column": "compliance", "justification": "<one sentence + citation(s)>"},
 "repeat_finding": {"applied": false, "history_id": null, "note": null},
 "evidence": [{"cite": "rule:CPR-NN", "label": "…"}, {"cite": "metric:$.tests…", "label": "…"}],
 "proposed_focus": "<what fieldwork should test, as controls to test>",
 "sample_source": "<analytics-full file name, e.g. split-purchases-windows.csv, or empty for rule-only>",
 "recommend_in_scope": true}
```

- Number the IDs `R-01`, `R-02`, … on the first run. **They never change afterwards**, because
  the auditor's decisions are keyed by ID.
- `recommend_in_scope`: `true` when likelihood ≥ 3 and impact ≥ 3, or when a repeat finding is
  applied; otherwise `false`, and `proposed_focus` says why it can wait. This rule compares
  scores; it involves no arithmetic.
- **Indicator language:** "payments cluster just below the threshold, to investigate", "no
  matching notice found: check the contract register". Never "fraud", "breach", "avoided",
  "non-compliant" or "off-contract spend" as fact. Never name a supplier, officer or service.
- `limitations`: data limits that bear on the ratings. The population is payments over £500 only,
  so counts are lower bounds; the annualised figures are estimates; statutory thresholds are null,
  so above-Threshold tests were skipped; and the gaps in history. Put figures only as placeholders.

## 10. Build and fix until clean

```
.venv/bin/python .claude/skills/risk-assessment/build_register.py outputs/risk-ratings.json
```

Repeat until `failures: 0`. Fix a failing citation by citing the evidence the sentence really
rests on, never a weaker stand-in. Treat every "literal figure typed" warning as a defect: replace
the figure with a placeholder or a citation. Check that `risks kept` equals the number of risks
you wrote, so that none was dropped. Never edit the builder or its outputs.

## 11. The re-run after the gate (the auditor has decided)

Read `outputs/auditor-comments.md`, the `## Decisions` table, and the Scope and general comments.
1. **approve**: keep the risk exactly as it is.
2. **amend**: change **exactly** what the comment asks (a score, the scope, the focus) and
   nothing else. Set `"auditor_override": true`. The changed justification keeps a real
   citation and adds the decision: `Auditor amendment: "<the comment, quoted>". …[rule:…]`.
3. **reject**: remove the risk from `risks` and add it to `excluded` as
   `{"id": "R-NN", "title": "…", "reason": "Rejected by the auditor: <the comment, quoted>"}`.
4. Add a `revision` block: `{"number": N, "changed": {"R-NN": "amended" | "rejected", …}}`. N is 1
   on the first revision and rises by one on each later one. `changed` lists **every** amend
   and reject applied so far, including those from earlier revisions.
5. Change nothing the auditor did not ask for: no re-scoring, no renumbering, no rewording of
   approved risks. Add a new risk only when the general comments ask for one, and give it the
   next free ID.
6. A blank decision means the gate is not closed. Build anyway, then report which IDs are
   still undecided.

Rebuild until `failures: 0`. The builder fails a decision that was not applied, a change
nobody asked for, and an `auditor_override` without an amend decision.

## 12. Report (under 400 words)

Give the builder's last lines (risks kept, excluded by validation, warnings, failures); the
scale used; one line per risk (ID, title, L, I, in scope or not); the themes excluded and why;
and on a re-run, the revision number and what changed. End with: **"Please open
`outputs/auditor-comments.md` and put approve, amend or reject against every risk (a comment
saying what and why for each amend or reject), fill Reviewer and Date, then ask for the
risk-assessor to be re-run."** On a re-run that closed the gate, end instead with: "Gate
check: run `build_pack.py --gate`."
