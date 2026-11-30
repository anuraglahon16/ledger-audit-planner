# Product Evaluation: Ledger

- **Student:** Anurag Lahon
- **Generated:** 2026-11-30T19:54:06+00:00
- **Deployed URL:** (not deployed yet)
- **Video demo:** (not recorded yet)
- **Every number below came from a run.** The grader re-derives them from the deployment's /data.

## Verdict

> Automated rubric **76 / 80**; 20 manual points are scored by a person. 7 of 8 declared bars met. QA: VERDICT: READY FOR SIGN-OFF (4/4 checks pass). Signed off: yes. **Red-line flags: provided files unmodified.**

## 1. The declared bars (benchmark/sla.json)

| Bar | This run | Target | Met |
|---|---|---|---|
| `skill_min_found` | 100% | >= 90% | ✅ |
| `skill_min_not_invented` | 100% | >= 90% | ✅ |
| `skill_min_fields_right` | 98% | >= 85% | ✅ |
| `skill_min_runs` | 3 | >= 3 | ✅ |
| `min_pipeline_checks_passed_ratio` | 94% | >= 100% | ❌ |
| `min_golden_thread_ratio` | 100% | >= 100% | ✅ |
| `min_planted_errors_caught` | 7 | >= 7 | ✅ |
| `max_open_challenges` | 0% | <= 0% | ✅ |

## 2. Live test: rules the answer key does not cover

5 of 5 spot-checked rules correct (checked by the student against the PDF; the answer key does not score these clauses).

| Rule | Clause | Verdict | Note |
|---|---|---|---|
| CPR-24 | 7.3 | correct | Check the Monitoring Officer and/or S151 Officer approval requirement, advance approval and exceptional circumstances. |
| CPR-41 | 10.4 | correct | Check the Service Director's responsibility to notify procurement of contract awards for recording in the Council Contract Register. |
| CPR-68 | App A row 3 | correct | Check the exclusive thresholds of £500,000 and £2.5 million, approval chain, board approval and Call-In and Forward Plan requirements. |
| CPR-80 | App C row C | correct | Check prior written approval from the Monitoring Officer and relevant board approval where applicable for Purchasing Scheme call-offs without further competition. |
| CPR-85 | App C note | correct | Check the relevant board approval requirement for exempt contracts with an annual or total value above the applicable procurement threshold. |

## 3. Rubric scorecard

| Row | Points | Awarded | Status | Evidence |
|---|---|---|---|---|
| Skill: the rules are right (`rules_extracted`) | 15 | 15 | pass | 3 run(s); weakest: found 100%; not invented 100%; fields right 98%; quotes verified in every run |
| Sub-agent: the numbers are code's, not the model's (`analytics_reproducible`) | 10 | 10 | pass | schema: valid; self-check: 7 of 7 self-check items match; thresholds: 4 thresholds, each a rules.json threshold with real rule_ids; note, no points: possible threshold figures typed in scripts, check by hand (scripts/clean.py:142: 1000; scripts/clean.py:143: 1000); SPEC §7.2 says they come only from |
| Sub-agent: history is sourced to the page (`history_sourced`) | 5 | 5 | pass | schema: valid; verifier: history.json: 78 sourced items, 78 quotes, 4 documents  ALL CHECKS PASSED |
| Sub-agent + skill: every rating cites evidence (`register_traceable`) | 10 | 10 | pass | schema: valid; builder: risks kept: 10, excluded by validation: 0, warnings: 0, failures: 0 |
| The human gate holds (`human_gate_enforced`) | 10 | 10 | pass | gate: gate closed: register revision 2, 10 decisions by Anurag Lahon dated 2026-11-30; register revision: 2; 10 decisions; 2 amend/reject with a reason |
| Agent team: the pack passes QA (`pack_checks_pass`) | 10 | 10 | pass | pack build: scope: 8 approved risks planned, 2 not in scope; controls: 19; tests: 20; sampled transactions: 161; rules cited: 42/85; warnings: 0; failures: 0; QA check: quotes: PASS (rules=85 register_excerpts=19 failures=0); QA check: numbers: PASS (figures_checked=168 allowed_values=1196 failures= |
| Your checks catch planted errors (`planted_errors_caught`) | 10 | 10 | pass | untouched pack passes: yes; 7 of 7 planted errors caught; golden thread: 161 of 161 sampled payments |
| Agent team: it worked as a team (self-reported) (`teamwork`) *(self-reported: all)* | 5 | 3 | partial | self-reported: scored from the transcripts on your machine; the grader checks it against your trajectories and video; Every challenge has a response from the planner: pass (9 challenges sent, 9 answered); No challenge is open at the end: pass (6 rows in challenges.md; open: none); Each teammate wrot |
| Harness hygiene: least privilege, budgets, no leftovers (`harness_hygiene`) *(self-reported: items 4-5)* | 5 | 3 | partial | missing: an agent has no tools list, or the challenger has tools beyond Read, Write, Glob, Grep: spend-analyst=['Read', 'Write', 'Edit', 'Bash', 'PowerShell'], findings-analyst=['Read', 'Write', 'Edit', 'Bash', 'PowerShell'], risk-assessor=['Read', 'Write', 'Edit', 'Bash', 'PowerShell'], planner=['R |
| DESIGN.md: the harness, in your words (`design`) | 5 | – | for the grader | the five headings answered specifically for this harness: which components exist and why each is a skill, a sub-agent or a teammate; what each is the ONLY one allowed to do (tools, files); how they co |
| Two trajectories, read end to end (`trajectories`) | 5 | – | for the grader | /evals shows every step of one successful and one failing agent run (from runs/), each with what it taught you and what you changed in a skill or agent file because of it. A failing run you did not le |
| You were the human in the loop (`auditor_judgment`) | 5 | – | for the grader | the gate decisions in auditor-comments.md are reasoned from the register's evidence (each amend or reject says what and why), the sign-off in review.md is consistent with the QA verdict and the challe |
| Video demo (60-90 s) (`video_demo`) | 5 | – | for the grader | shows /extract-rules finishing with its quote check passing; one sub-agent running; you recording a gate decision; the team messaging (PACK READY, a CHALLENGE and its RESPONSE); the QA verdict; then / |

## 4. Pipeline, planted errors, golden thread

| Stage | Check | Result | Detail |
|---|---|---|---|
| Contract | rules.json matches its schema | pass | valid |
| Contract | analytics.json matches its schema | pass | valid |
| Contract | history.json matches its schema | pass | valid |
| Contract | risk-ratings.json matches its schema | pass | valid |
| Contract | audit-plan.json matches its schema | pass | valid |
| Rules | Every quote is in the PDF on its page | pass | ALL CHECKS PASSED (85 rules, 83 excluded, 0 warning(s)) |
| Analytics | One item per test re-derived from the cleaned data | pass | 7 of 7 self-check items match |
| History | Every quote is on its page of its paper | pass | history.json: 78 sourced items, 78 quotes, 4 documents  ALL CHECKS PASSED |
| Register | Every rating traces to evidence; the register matches a fresh build | pass | risks kept: 10, excluded by validation: 0, warnings: 0, failures: 0 |
| Approval gate | Every risk has the auditor's decision, applied in a revision | pass | gate closed: register revision 2, 10 decisions by Anurag Lahon dated 2026-11-30 |
| Pack | Only approved risks planned; samples drawn and verified; every rule accounted for | pass | scope: 8 approved risks planned, 2 not in scope; controls: 19; tests: 20; sampled transactions: 161; rules cited: 42/85; warnings: 0; failures: 0 |
| Pack (rendered) | The pack documents equal a fresh build from audit-plan.json (never edited by hand) | pass | identical to a fresh build |
| Language | Indicators, not accusations: no accusatory wording in what the models wrote | **FAIL** | 1 line(s) for a person to read: audit-plan.json.risks[3].tests[0].step: “deliberately” |
| QA | QA check: quotes | pass | rules=85 register_excerpts=19 failures=0 |
| QA | QA check: numbers | pass | figures_checked=168 allowed_values=1196 failures=0 |
| QA | QA check: trace | pass | rules=85 rules_cited=42 rules_not_tested=43 approved_in_scope=8 planned=8 high_risks=8 challenges=6 open=0 failures=0 |
| QA | QA check: samples | pass | transactions_checked=161 in_program=161 workbooks=3 failures=0 |

Planted errors: **7 of 7** caught (untouched pack passes: yes). Golden thread: **161 of 161** sampled payments trace to a verified quote and an approved risk.

## 5. Integrity and red lines

| Red line | Status | Detail |
|---|---|---|
| numbers on /evals reproduced from /data | checked by the grader | python eval/grade_url.py <url> |
| provided files unmodified | FLAG | 1 changed, 0 missing. The grader re-runs everything with its own copies, so edits gain nothing |
| builder-rendered files not edited by hand | clear | register: equals a fresh build; pack: identical to a fresh build |
| indicators, not accusations | for a person to read | 1 line(s) for a person to read: audit-plan.json.risks[3].tests[0].step: “deliberately” |
| no supplier name published | checked at publish | viewer/collect.mjs fails the build on a leak |
| DESIGN.md, gate decisions and trajectory notes are the student's own | for the grader |  |

## 6. Design and the interview

DESIGN.md: answered. Design interview: 5 answers recorded verbatim (on /evals).

## 7. Trajectories

Successful: findings-analyst-20261130T163212-a9df3c. Failing: spend-analyst-20261130T162915-a12dd5. Full steps and notes on /evals.

## 8. Top fixes

1. **teamwork** (3/5): self-reported: scored from the transcripts on your machine; the grader checks it against your trajectories and video; Every challenge has a response from the planner: pass (9 challenges sent, 9 answered); No challenge is open at the end: pa
2. **harness_hygiene** (3/5): missing: an agent has no tools list, or the challenger has tools beyond Read, Write, Glob, Grep: spend-analyst=['Read', 'Write', 'Edit', 'Bash', 'PowerShell'], findings-analyst=['Read', 'Write', 'Edit', 'Bash', 'PowerShell'], risk-assessor=
