# Procurement audit: planning memo

*Generated 2026-11-30T00:00:00Z by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 2), `auditor-comments.md` by Anurag Lahon dated 2026-11-30, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

## Purpose

This pack plans an internal audit of the council's procurement controls over the published payments from 2026-05-01 to 2026-07-31. It tests whether the controls the Contract Procedure Rules require operated for the risks the auditor approved at the gate.
Every risk in this pack is an indicator to investigate, drawn from patterns in public data. Nothing here asserts wrongdoing by the council, a department, an officer, a provider or a supplier. A pattern is a reason to look at the records, not a conclusion.

## Background

The Rules set the competition route by contract value [rule:CPR-71] [rule:CPR-72] [rule:CPR-74] [rule:CPR-76], forbid splitting a contract to avoid them [rule:CPR-15], set the decision maker for each award band [rule:CPR-05] [rule:CPR-66] [rule:CPR-67] [rule:CPR-68] [rule:CPR-69], require contract notices on the CDP [rule:CPR-73] [rule:CPR-75] and a contract register [rule:CPR-41], require approval of extensions and variations [rule:CPR-81] [rule:CPR-82] [rule:CPR-83], and exempt care and education placements from competition provided the reasons for the choice of provider are recorded on the case notes [rule:CPR-84].
The data used are the council's published payments (8,534 payments after exclusions, covering 3 months), the Contracts Finder notice export (141 council notice rows kept) and the committee papers that record past audit opinions. Python scripts computed every figure; this memo quotes them through placeholders.
The risk register was rated by the risk-assessor and decided by the auditor at the gate; this pack plans revision 2 of the register. The auditor approved six risks as rated. The placements risk keeps the amendment applied in revision 1, which brought it into scope with a raised likelihood because the split-purchase test also flags windows in the placement tag (194 windows). The off-contract risk was amended in revision 2 to add a separate sample of high-value agency-staff suppliers with no matching notice (high-value suppliers dominated by the agency-staff tag: 1) alongside the existing general procurement sample. Two lower-rated risks, waivers and grants, stay out of scope by the auditor's decision. This pack plans exactly the approved, in-scope risks.
The council's Risk Management Strategy states the corporate-register threshold two ways. Following the auditor's reading recorded in the register's scale note, this pack treats the Figure 4 reading (a score of 9 or above) as the conservative planning criterion, records that Table 4 sets a conflicting, higher band, and notes that the council's clarification is to be sought before either reading is treated as definitive. Sample sizes follow the register's scores and are unaffected by which reading is confirmed.

## Scope

The register lists 10 rated risks. The auditor recorded 10 decisions by Anurag Lahon dated 2026-11-30: 8 risks are approved and in scope, and 2 are not.

| ID | Risk | Score | Band | Decision | Auditor comment |
|---|---|---|---|---|---|
| R-02 | Possible split purchases below competition thresholds | 16 | Extreme (Red) | approve | High risk of circumventing competitive procurement requirements. |
| R-01 | Payments clustering just below quotation thresholds | 12 | Medium - High (Amber) | approve | Investigate potential systematic threshold avoidance. |
| R-03 | High-value suppliers with no matching contract notice | 12 | Medium - High (Amber) | amend | Change focus to include high-value agency-staff suppliers with no matching contract notice because the material value of these payments warrants investigation. Add a separate agency-staff sample while retaining the existing general procurement sample. Verify valid contracts, framework agreements and applicable approvals before concluding non-compliance. Retain likelihood 3 and impact 4. (auditor override applied) |
| R-05 | Spend running above the awarded contract value | 12 | Medium - High (Amber) | approve | Investigate approved contract variations and potential overspending. |
| R-06 | Possible duplicate payments | 12 | Medium - High (Amber) | approve | Retain impact 4 because repeated payments may represent legitimate recurring charges rather than actual financial losses. |
| R-09 | Key Decision and higher-band approvals | 12 | Medium - High (Amber) | approve | Retain the existing risk score and scope because of the potentially significant impact of unauthorized high-value decisions. |
| R-04 | Spend continuing after every notice has expired | 9 | Medium - High (Amber) | approve | Verify contract extensions and renewal arrangements. |
| R-07 | Care and education placements: record of the choice of provider | 9 | Medium - High (Amber) | amend | Bring into scope and increase likelihood from 2 to 3 because potential split-purchase patterns were identified among care and education placements. Retain impact 3. This amendment has already been applied in revision 1 and must not be applied a second time. (auditor override applied) |

**Not in scope**

- R-08: Waivers and exceptions to the Rules: approve; rated, recommended out of scope; approved as rated
- R-10: Grants that may be procurements: approve; rated, recommended out of scope; approved as rated

## Approach

The audit is risk-based and control-led. For each approved risk the pack names the control the Rules require, the owner the Rules name (or says the Rules name none), and a test that says what to obtain, what to compare and what a pass looks like.
Samples are drawn by recipe, not chosen by hand. The builder applies each recipe to the analytics files, ranks by exposure (largest window total, payment, annualised estimate or ratio first), and verifies every sampled payment against its workbook row. Sample size follows the risk score. General procurement is the population for every risk except two drawn by the auditor's amendments: the placements risk, whose sample is drawn from split-purchase windows in the placement tag, and the separate agency-staff sample under the off-contract risk, drawn from high-value suppliers in the agency-staff tag with no matching notice.
Where two tests could pull the same payments, within a risk or across risks, the later test excludes the suppliers and payments any earlier test drew, so each sampled payment is vouched once. The one exception is the same-run duplicate test, which keeps suppliers drawn earlier so that the largest candidate groups are tested; none of its payments was drawn by an earlier test. The Key Decision band windows are drawn first, under the approvals risk, and the split-purchase test then examines their aggregation without pulling them again. Document and enquiry tests carry a note saying what is examined instead of a payment sample.
Following the auditor's general comments, every test that could point to non-compliance first checks for a valid contract, a framework call-off or other permitted arrangement, an approved extension, variation or exception, and a legitimate recurring charge before any exception is recorded. Where a waiver is relied on in T-01.1 or T-02.2, the test verifies that waiver itself: its advance grant and approvals, its full documentation and written reasons, and its advance exception report to the relevant board [rule:CPR-24] [rule:CPR-29] [rule:CPR-30]. Every risk cites its metric or past finding, every control and test cites a rule, and every sampled payment is tied to a test, a control and an approved risk.

The programme holds 19 expected controls and 20 test steps, with 161 sampled transactions worth £12,591,966.16, each traceable to its row in the council's published workbooks (see `audit-program.md` and `outputs/samples/`).

## Rules coverage

42 of 85 rules in `rules.json` are cited by a risk, a control or a test. The remaining 43 are not tested in this audit, for these reasons:

- Statutory procurement thresholds not supplied by the auditor (they stay null), so routes and duties that start at the Threshold cannot be identified or sampled from the payments: CPR-01, CPR-12, CPR-16, CPR-21, CPR-33, CPR-36, CPR-37, CPR-77
- Tender administration and supplier vetting on the e-tendering system are not observable in published payment data, and no approved risk rests on them: CPR-11, CPR-13, CPR-17, CPR-18, CPR-19
- Contract drafting clauses, indemnities, insurance, bonds and contract risk assessment: tested in a contract management audit, not this procurement audit: CPR-39, CPR-42, CPR-43, CPR-44, CPR-45, CPR-46, CPR-47, CPR-48, CPR-49, CPR-50, CPR-51, CPR-52, CPR-53, CPR-54, CPR-55, CPR-56, CPR-57
- Sealing, signature, document custody and Counsel: governance controls outside this procurement audit scope: CPR-40, CPR-58, CPR-59, CPR-60, CPR-61, CPR-62, CPR-63, CPR-64, CPR-65
- Budgetary provision, Transparency Code publication and monthly board reporting: finance and governance controls that no approved risk rests on and that payment data cannot test: CPR-03, CPR-06, CPR-10
- The Provider Selection Regime is not identifiable in published payment data or the notice export, and no approved risk rests on it: CPR-79

## Limitations

- The population is the published payments only, so split-purchase, clustering and duplicate counts are lower bounds. Payees published as Redacted (2,015 rows) cannot be tested at supplier level and are excluded from supplier recipes.
- The statutory procurement thresholds are not supplied by the auditor and stay null. Routes that start at the Threshold cannot be sampled, and tests that depend on which side of the Threshold a contract falls record both possible approval routes.
- Contracts Finder holds only notices above its publication threshold, and the export may be incomplete for earlier years. A missing notice is a prompt to check the council's contract register, never evidence of off-contract spend.
- Placement windows group payments to one provider by payment date; they may cover several individuals' placements, so a window is a prompt to check how the placement value was assessed, not evidence of splitting. Case notes are not in the published data and must be viewed under the council's data protection arrangements.
- The committee papers give audit titles and opinions only. The strategic risk register is exempt, and the agreed actions and finding details are not in the papers, so past findings cannot be matched to specific controls.
- Waivers and exceptions are not a standalone risk in this pack. Individual waivers are verified only where T-01.1 or T-02.2 relies on one; the completeness of the council's waiver register and wider waiver patterns across the period remain untested, as the auditor recorded at the gate.

## Review and sign-off

The challenger's points and their status are in `challenges.md`; points marked *for the auditor* need a decision at sign-off. The QA reviewer's checks and verdict are in `review.md`, which ends with the sign-off block.
