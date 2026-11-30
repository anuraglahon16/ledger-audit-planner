# Procurement audit: planning memo

*Generated 2026-11-29T00:00:00Z by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 1), `auditor-comments.md` by Anurag Lahon dated 2026-11-29, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

## Purpose

This pack plans an internal audit of the council's procurement controls over the published payments from 2026-05-01 to 2026-07-31. It tests whether the controls the Contract Procedure Rules require operated for the risks the auditor approved at the gate.
Every risk in this pack is an indicator to investigate, drawn from patterns in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier. A pattern is a reason to look at the records, not a conclusion.

## Background

The Rules set the competition route by contract value [rule:CPR-66] [rule:CPR-67] [rule:CPR-71], forbid splitting a requirement to avoid them [rule:CPR-11], set the approver for each award band [rule:CPR-62] [rule:CPR-63] [rule:CPR-64] [rule:CPR-65], require notices on the CDP [rule:CPR-68] and approval of extensions and variations [rule:CPR-76] [rule:CPR-77] [rule:CPR-78].
The data used are the council's published payments (8,534 payments after exclusions, covering 3 months), the Contracts Finder notice export (141 council notice rows kept) and the committee papers that record past audit opinions. Python scripts computed every figure; this memo quotes them through placeholders.
The risk register was rated by the risk-assessor and decided by the auditor at the gate. The auditor approved six risks as rated and amended one to bring it into scope with its score unchanged; three lower-rated risks stay out of scope by the auditor's decision. This pack plans exactly the approved, in-scope risks.

## Scope

The register lists 10 rated risks. The auditor recorded 10 decisions by Anurag Lahon dated 2026-11-29: 7 risks are approved and in scope, and 3 are not.

| ID | Risk | Score | Band | Decision | Auditor comment |
|---|---|---|---|---|---|
| R-02 | Possible split purchases below competition thresholds | 16 | Extreme | approve | High risk of circumventing competitive procurement requirements. |
| R-01 | Payments clustering just below quotation and tender thresholds | 12 | Medium - High | approve | Investigate potential systematic threshold avoidance. |
| R-06 | Candidate duplicate payments | 12 | Medium - High | approve | Potential financial loss requires investigation. |
| R-03 | High-value suppliers with no matching contract notice found | 9 | Medium - High | approve | Verify whether valid contracts exist before concluding non-compliance. |
| R-04 | Spend with suppliers whose notices have all expired | 9 | Medium - High | approve | Verify contract extensions and renewal arrangements. |
| R-05 | Spend running above the awarded contract value | 9 | Medium - High | approve | Investigate approved contract variations and potential overspending. |
| R-09 | Key Decision and delegated approvals at the higher bands | 8 | Medium - High | amend | Bring into scope, retaining the existing risk score, because of the potentially significant impact of unauthorized high-value decisions. (auditor override applied) |

**Not in scope**

- R-08: Waivers and exceptions to the competitive process: approve; rated, recommended out of scope; approved as rated
- R-10: Grants that may be procurement: approve; rated, recommended out of scope; approved as rated
- R-07: Record of reasons for the choice of placement provider: approve; rated, recommended out of scope; approved as rated

## Approach

The audit is risk-based and control-led. For each approved risk the pack names the control the Rules require, the owner the Rules name, and a test that says what to obtain, what to compare and what a pass looks like.
Samples are drawn by recipe, not chosen by hand. The builder applies each recipe to the analytics files, ranks by exposure (largest value, window total, annualised estimate or ratio first), and verifies every sampled payment against its workbook row. Sample size follows the risk score: larger for the higher-rated risks, smaller below. General procurement is the default population; placements are left to a separate review because the auditor kept the placement risk out of scope.
Where two tests could pull the same payments, within a risk or across risks, the later test excludes the suppliers and payments an earlier test drew, so each sampled payment is vouched once. Document and enquiry tests carry a note saying what is examined instead of a payment sample, and some of them deliberately revisit the suppliers or windows an earlier test drew without pulling new payments.
Traceability is kept end to end, as the auditor asked at the gate: every risk cites its metric or past finding, every control and test cites a rule, and every sampled payment is tied to a test, a control and an approved risk.

The programme holds 16 expected controls and 17 test steps, with 137 sampled transactions worth £11,141,788.64, each traceable to its row in the council's published workbooks (see `audit-program.md` and `outputs/samples/`).

## Rules coverage

32 of 80 rules in `rules.json` are cited by a risk, a control or a test. The remaining 48 are not tested in this audit, for these reasons:

- Statutory procurement thresholds not supplied by the auditor (they stay null), so routes and duties that start at the Threshold cannot be identified or sampled from the payments: CPR-01, CPR-08, CPR-09, CPR-12, CPR-17, CPR-32, CPR-33, CPR-72, CPR-80
- Remaining waiver and exception requirements (discretionary exceptions, the general documentation and approval conditions): the auditor kept the waivers risk out of scope at the gate; tests here check a waiver's grant, value-band approval and advance report only where one is relied on: CPR-20, CPR-25, CPR-28, CPR-29
- Tender administration and supplier vetting on the e-tendering system are not observable in published payment data and no approved risk rests on them: CPR-07, CPR-13, CPR-14, CPR-15
- Contract drafting clauses, insurance, bonds and contract risk assessment: tested in a contract management audit, not this procurement audit: CPR-35, CPR-38, CPR-39, CPR-40, CPR-41, CPR-43, CPR-44, CPR-45, CPR-46, CPR-47, CPR-48, CPR-49, CPR-50, CPR-51, CPR-52, CPR-53, CPR-54
- Sealing, signature, document custody and Counsel: governance controls outside this procurement audit's scope: CPR-36, CPR-55, CPR-56, CPR-57, CPR-58, CPR-59, CPR-60, CPR-61
- Budgetary provision and monthly board reporting: finance and governance controls that no approved risk rests on and that payment data cannot test: CPR-03, CPR-06
- Purchasing Scheme advice, PSR and statutory exclusion routes are not identifiable in published payment data or the notice export: CPR-30, CPR-31, CPR-73, CPR-74

## Limitations

- The population is the published payments only, so split-purchase and duplicate counts are lower bounds. Payees published as Redacted (2,015 rows) cannot be tested at supplier level and are excluded from supplier recipes.
- The statutory procurement thresholds are not supplied by the auditor and stay null. Routes that start at the Threshold cannot be sampled, and tests that depend on which side of the Threshold a contract falls record both possible approval routes.
- Contracts Finder holds only notices above its publication threshold, and the export may be incomplete for earlier years. A missing notice is a prompt to check the council's contract register, never evidence of off-contract spend.
- The committee papers give audit titles and opinions only. The strategic risk register is exempt, and the planned-audit list, agreed actions and finding details are not in the papers, so past findings cannot be matched to specific controls.
- Open point for the auditor: the gate comments ask that the revised scope be confirmed to fit the declared audit budget. No audit budget or days allocation is declared in the inputs available to the planner, so the budget fit is left for the auditor to confirm before fieldwork.

## Review and sign-off

The challenger's points and their status are in `challenges.md`; points marked *for the auditor* need a decision at sign-off. The QA reviewer's checks and verdict are in `review.md`, which ends with the sign-off block.
