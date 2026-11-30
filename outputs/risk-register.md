# Procurement audit planning: risk register

*Generated 2026-11-30T12:00:00Z from `rules.json`, `analytics.json`, `history.json` via `risk-ratings.json`. Status: REVISION 2 for auditor sign-off. Every rating below cites a rule, a named metric or a history item; all figures are inserted from analytics.json by the builder.*

*Revision 2, following auditor comments dated 2026-11-30. Changed: R-07 (amended), R-03 (amended).*

**Indicators, not findings.** Every risk describes a pattern in public data or a control to test. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

## Scoring scale

Council scale from `risk-management-strategy-2024-27.pdf` (p.18): likelihood 1–5 × impact 1–5, read from the 5×5 matrix; bands from Table 4.

| Likelihood | Label | Definition |
|---|---|---|
| 1 | Rare | Risk is very rare and highly unlikely to occur within a 12 month period (–<2%) |
| 2 | Unlikely | Risk is unlikely to occur within a 12 month period (2% - 29%) |
| 3 | Likely | Risk is likely to occur within a 12 month period (30% - 69%) |
| 4 | Almost Certain | Risk is almost certain to occur within a 12 month period (70% - 99%) |
| 5 | Certain | Risk will occur within a 12 month period (100%) |

| Impact | Label | Financial band | Compliance descriptor |
|---|---|---|---|
| 1 | Negligible | Less than 0.01% annual WBC budget £17.5k | Negligible possibility of legal challenge or regulatory interest |
| 2 | Minor | 0.01% - 0.1% of annual WBC budget £17.5k - £175k | Low possibility of legal challenge. Low possibility regulatory interest |
| 3 | Medium | 0.1% - 0.3% annual WBC budget £175k -500k | Reasonable possibility of successful legal challenge. Reasonable possibility of regulatory interest. |
| 4 | Major | 0.25% - 1% annual WBC budget £500k £2M | High possibility of legal challenge. High possibility of regulatory intervention. |
| 5 | Critical | > 1% annual WBC budget >£2m | Probable legal challenge with penalties. Probable regulatory intervention. |

| Band | Scores | Escalation |
|---|---|---|
| Extreme (Red) | 15 -25 | Add to Corporate Risk Register and mitigation action. |
| Medium - High (Amber) | 8-12 | Seek assurance that identified controls are effective |
| Moderate | 4-6 | None |
| Low (Green) | Up to 3 | None |

> The strategy states the corporate-register threshold two ways (see history D-02); the register marks the Figure 4 reading as the conservative planning criterion, records the conflicting Table 4 band, and clarification is to be sought from the council before either reading is treated as definitive.

> Figure 4 corporate-register rule: score ≥ 9. Marked per risk below as "CRR rule".

## Summary

| ID | Risk | L | I | Score | Matrix label | Band | CRR rule | Recommend in scope |
|---|---|---|---|---|---|---|---|---|
| R-02 | Possible split purchases below competition thresholds | 4 | 4 | 16 | Extreme | Extreme (Red) | yes | yes |
| R-01 | Payments clustering just below quotation thresholds | 4 | 3 | 12 | High | Medium - High (Amber) | yes | yes |
| R-03 | High-value suppliers with no matching contract notice | 3 | 4 | 12 | High | Medium - High (Amber) | yes | yes |
| R-05 | Spend running above the awarded contract value | 3 | 4 | 12 | High | Medium - High (Amber) | yes | yes |
| R-06 | Possible duplicate payments | 3 | 4 | 12 | High | Medium - High (Amber) | yes | yes |
| R-09 | Key Decision and higher-band approvals | 3 | 4 | 12 | High | Medium - High (Amber) | yes | yes |
| R-04 | Spend continuing after every notice has expired | 3 | 3 | 9 | High | Medium - High (Amber) | yes | yes |
| R-07 | Care and education placements: record of the choice of provider | 3 | 3 | 9 | High | Medium - High (Amber) | yes | yes |
| R-08 | Waivers and exceptions to the Rules | 2 | 3 | 6 | Moderate | Moderate | no | no |
| R-10 | Grants that may be procurements | 2 | 3 | 6 | Moderate | Moderate | no | no |

## Risks

### R-02: Possible split purchases below competition thresholds

**Theme:** Split purchases below competition thresholds (the anti-avoidance rule)  
**Score:** 16 (Extreme; band Extreme (Red))

**Risk.** Repeated general procurement payments to the same supplier within short windows sum past a competition threshold while each stays below it, to investigate whether each set was one requirement that should have been competed.

**Likelihood 4 (Almost Certain).** Base 4: the split-purchase test flags 89 windows in general procurement [metric:$.tests.split_purchases.general_procurement.windows] against the anti-avoidance rule [rule:CPR-15], and the independent clustering test shows general procurement payments bunched below the three-quote band [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement].

**Impact 4 (Major; driving column: compliance).** Some windows sum past the full-tender and Key Decision band [metric:$.tests.split_purchases.t_500000.general_procurement_windows], where splitting would bypass a competitive tender and a Key Decision [rule:CPR-76] [rule:CPR-04], a high possibility of legal challenge on the council's Major compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.split_purchases.general_procurement.windows] = **89**, Split-purchase windows in general procurement
- [metric:$.tests.split_purchases.t_25000.general_procurement_windows] = **84**, General procurement windows crossing the three-quote threshold
- [metric:$.tests.split_purchases.t_500000.general_procurement_windows] = **5**, General procurement windows crossing the tender and Key Decision threshold
- [metric:$.tests.split_purchases.general_procurement.suppliers] = **53**, Suppliers with split-purchase windows in general procurement
- [rule:CPR-15] clause 6.16 (p.5): "There shall be no artificial splitting or disaggregation of a contract to avoid the application of the provisions of the Procurement Legislation and/or these Ru…"
- [rule:CPR-76] clause App B row C (p.12): "Full competitive tender process applies and at least five written tenders must be sought via the Procurement Portal."

**Proposed focus.** For a sample of flagged windows, test whether the payments relate to one requirement, how the total contract value was assessed, and whether the procurement route matched the aggregated value; obtain the quotes, tender or approval record for each.  
**Sample source:** `split-purchases-windows.csv`

### R-01: Payments clustering just below quotation thresholds

**Theme:** Quotes and tenders at the thresholds (threshold clustering)  
**Score:** 12 (High; band Medium - High (Amber))

**Risk.** General procurement payments cluster just below the quotation thresholds, to investigate whether the required number of quotes was sought for each purchase.

**Likelihood 4 (Almost Certain).** Base 4: the clustering test flags 9 general procurement payments just below the three-quote band [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement] and 87 just below the one-quote band [metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement], and the independent split-purchase test points the same way with 89 general procurement windows [metric:$.tests.split_purchases.general_procurement.windows].

**Impact 3 (Medium; driving column: compliance).** If quotes were not sought the consequence is a breach of the internal quotation rules below the statutory Threshold [rule:CPR-72] [rule:CPR-71], which reads as a reasonable possibility of challenge or regulatory interest on the council's Medium compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement] = **9**, General procurement payments just below the three-quote band
- [metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement] = **87**, General procurement payments just below the one-quote band
- [metric:$.tests.threshold_clustering.t_25000.suppliers_in_band] = **22**, Suppliers with payments in the band below the three-quote threshold
- [rule:CPR-72] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [rule:CPR-71] clause App B row A (p.12): "At least one quote must be sought from an appropriate source."

**Proposed focus.** For a sample of payments in the bands just below the quotation thresholds, test that the quotes the Rules require were sought and recorded in the Procurement Portal, and that the total contract value was assessed before the route was chosen.  
**Sample source:** `threshold-clustering.csv`

### R-03: High-value suppliers with no matching contract notice

**Theme:** High-value suppliers without evidence of a compliant award (off_contract)  
**Score:** 12 (High; band Medium - High (Amber))

**Auditor override.** This score was set by the auditor at the gate (see `outputs/auditor-comments.md`); the justification below quotes the decision and keeps its own citations.

**Risk.** Some high-value general procurement suppliers have no matching published contract notice, a prompt to check the contract register and award records; no matching notice found is not evidence that no compliant award exists.

**Likelihood 3 (Likely).** Auditor amendment: "Change focus to include high-value agency-staff suppliers with no matching contract notice" and "Add a separate agency-staff sample while retaining the existing general procurement sample. Retain likelihood 3 and impact 4." Base 3: the notice-matching test finds no matching notice for 168 general procurement suppliers [metric:$.tests.off_contract.no_notice_found_general_procurement] against the requirement to publish a contract notice and a contract register [rule:CPR-73] [rule:CPR-09], and the high-value supplier test shows 1 suppliers dominated by the agency-staff tag [metric:$.tests.high_value_suppliers.by_dominant_tag.agency_staff.suppliers] whose notice match is to be checked.

**Impact 4 (Major; driving column: compliance).** If a high-value requirement was let without an advertised and recorded award, the consequence is exposure under the advertising and transparency rules [rule:CPR-73] [rule:CPR-08], a high possibility of legal challenge or regulatory intervention on the council's Major compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.off_contract.no_notice_found_general_procurement] = **168**, General procurement suppliers with no matching notice
- [metric:$.tests.off_contract.near_candidates] = **67**, Suppliers with only a near (fuzzy) notice match
- [metric:$.tests.off_contract.suppliers_tested] = **673**, High-value suppliers tested
- [rule:CPR-73] clause App B row B1 (p.12): "A contract notice must be published on the CDP"
- [rule:CPR-09] clause 5.2.1 (p.3): "A register of contracts, including those in progress and those awarded, with key information such as the contract value, duration and supplier."
- [metric:$.tests.high_value_suppliers.by_dominant_tag.agency_staff.suppliers] = **1**, High-value suppliers dominated by the agency-staff tag

**Proposed focus.** Draw two separate samples of high-value suppliers with no matching notice: the existing general procurement sample and a separate agency-staff sample. For each, check the contract register and procurement files for the award route, a valid contract, framework agreement or call-off, the notice or the recorded exemption, and the approval at the right band, before reaching any conclusion; a missing notice is a risk indicator to check, not evidence.  
**Sample source:** `high-value-suppliers.csv`

### R-05: Spend running above the awarded contract value

**Theme:** Spend above the awarded value (variations, App C)  
**Score:** 12 (High; band Medium - High (Amber))

**Risk.** Annualised spend with some suppliers runs above the annual rate of their awarded contract value, to investigate whether a variation was approved; the comparison uses estimates and may reflect other contracts with the same supplier.

**Likelihood 3 (Likely).** Base 3: the spend-versus-award test flags 12 suppliers whose annualised spend exceeds the award rate [metric:$.tests.spend_vs_award.flagged] against the variation approval rules [rule:CPR-82] [rule:CPR-83].

**Impact 4 (Major; driving column: compliance).** If scope grew without an approved variation, the consequence is a contract modification without the prior approvals the Rules require [rule:CPR-82] [rule:CPR-83], a high possibility of legal challenge on the council's Major compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.spend_vs_award.flagged] = **12**, Suppliers with annualised spend above the award rate
- [metric:$.tests.spend_vs_award.suppliers_compared] = **23**, Suppliers compared
- [metric:$.tests.spend_vs_award.flagged_annualised_estimate] = **5,353,417.28**, Annualised estimate of flagged spend
- [rule:CPR-82] clause App C row E (p.14): "For contract value below the Threshold prior written approval from the Monitoring Officer and S151 Officer is required."
- [rule:CPR-83] clause App C row E (p.14): "For contract value greater than the Threshold, approval of the relevant board, following the submission of an extension report to the relevant board with recomm…"

**Proposed focus.** For a sample of flagged suppliers, reconcile spend to the awarded value, identify any variation, and test that it was approved in advance by the Monitoring Officer, the S151 Officer and the relevant board.  
**Sample source:** `spend-vs-award.csv`

### R-06: Possible duplicate payments

**Theme:** Duplicate payments  
**Score:** 12 (High; band Medium - High (Amber))

**Risk.** Groups of general procurement payments share the same supplier and amount, to investigate whether any is a duplicate that was paid twice or a legitimate recurring charge.

**Likelihood 3 (Likely).** Base 3: the duplicate test flags 53 same-run groups in general procurement [metric:$.tests.duplicates.same_timestamp.general_procurement_groups], with further groups on different dates [metric:$.tests.duplicates.different_time.general_procurement_groups].

**Impact 4 (Major; driving column: financial).** If duplicates were paid the consequence is money lost; the repeated value in same-run groups is 2,565,426.19 [metric:$.tests.duplicates.same_timestamp.repeat_gbp], a ceiling of exposure rather than a loss since many repeats will be recurring charges, so the Major financial descriptor is the plausible level [history:scoring_method].

**Evidence.**

- [metric:$.tests.duplicates.same_timestamp.general_procurement_groups] = **53**, Same-run duplicate groups in general procurement
- [metric:$.tests.duplicates.different_time.general_procurement_groups] = **34**, Different-date duplicate groups in general procurement
- [metric:$.tests.duplicates.same_timestamp.repeat_gbp] = **2,565,426.19**, Repeated value in same-run groups
- [history:AUD-15] Accounts Payable audit (opinion as printed) (audit-completed-work-2025-26-q3.pdf, p.1)

**Proposed focus.** For a sample of duplicate groups, trace each payment to its invoice and purchase order, and test the duplicate-invoice controls in accounts payable; confirm any recovery of a true duplicate.  
**Sample source:** `duplicates-groups.csv`

### R-09: Key Decision and higher-band approvals

**Theme:** Key Decision and delegated-authority approvals at the higher bands (App A)  
**Score:** 12 (High; band Medium - High (Amber))

**Risk.** Awards at the higher bands require a Key Decision or Executive approval; some general procurement payment windows sum into these bands, to investigate whether the approval route matched the aggregated value.

**Likelihood 3 (Likely).** Base 3: the split-purchase test flags 5 general procurement windows summing into the Key Decision band [metric:$.tests.split_purchases.t_500000.general_procurement_windows] against the Key Decision approval rule [rule:CPR-68].

**Impact 4 (Major; driving column: compliance).** If an award in the higher bands lacked a Key Decision or Executive approval, the consequence is a decision taken without authority [rule:CPR-04] [rule:CPR-69], a high possibility of legal challenge on the council's Major compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.split_purchases.t_500000.general_procurement_windows] = **5**, General procurement windows summing into the Key Decision band
- [rule:CPR-04] clause 4.3 (p.3): "Any contract award with a value over £500,000 is a Key Decision of the Council."
- [rule:CPR-68] clause App A row 3 (p.11): "The award of these contracts shall be a Key Decision delegated to the relevant Service Director in consultation with the relevant Portfolio Holder (following re…"
- [rule:CPR-69] clause App A row 4 (p.11): "Contracts with a value in excess of £2.5million shall require Executive approval, which may be given as below."

**Proposed focus.** For a sample of higher-band awards and flagged windows, test that the Key Decision, the board report or the Executive approval exists and predates the award.  
**Sample source:** `split-purchases-windows.csv`

### R-04: Spend continuing after every notice has expired

**Theme:** Spend with suppliers whose every notice has expired (extensions, App C)  
**Score:** 9 (High; band Medium - High (Amber))

**Risk.** Payments continue to suppliers whose every matched contract notice has passed its end date, to investigate whether an extension was approved and recorded.

**Likelihood 3 (Likely).** Base 3: the expired-notice test flags 7 suppliers still paid after every matched notice ended [metric:$.tests.expired_notice_spend.suppliers] against the extension approval rule [rule:CPR-81].

**Impact 3 (Medium; driving column: compliance).** If an extension was not approved, the consequence is a breach of the extension approval requirement [rule:CPR-81] [rule:CPR-82], a reasonable possibility of challenge on the council's Medium compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.expired_notice_spend.suppliers] = **7**, Suppliers paid after every matched notice ended
- [metric:$.tests.expired_notice_spend.annualised_estimate] = **761,467.68**, Annualised estimate of that spend
- [rule:CPR-81] clause App C row D (p.14): "Approval of the S151 Officer"
- [rule:CPR-82] clause App C row E (p.14): "For contract value below the Threshold prior written approval from the Monitoring Officer and S151 Officer is required."

**Proposed focus.** For a sample of flagged suppliers, obtain the contract and any extension or variation, and test that the S151 Officer (and where needed the Monitoring Officer) approved it before the original term ended.  
**Sample source:** `expired-notice-spend.csv`

### R-07: Care and education placements: record of the choice of provider

**Theme:** Care and education placements and their exemption  
**Score:** 9 (High; band Medium - High (Amber))

**Auditor override.** This score was set by the auditor at the gate (see `outputs/auditor-comments.md`); the justification below quotes the decision and keeps its own citations.

**Risk.** Placement contracts are exempt from competition but require a record of the reasons for the choice of provider on the case notes; this record is not observable in published spend; tested from council records.

**Likelihood 3 (Likely).** Auditor amendment: "Bring into scope and increase likelihood from 2 to 3 because potential split-purchase patterns were identified among care and education placements." The split-purchase test flags 194 windows in the placement tag [metric:$.tests.split_purchases.care_or_education_placement.windows], and the case-note record is not observable in published spend [rule:CPR-84].

**Impact 3 (Medium; driving column: compliance).** If the reasons were not recorded, the consequence is a breach of the exemption's record-keeping and approval conditions [rule:CPR-84] [rule:CPR-85], a reasonable possibility of regulatory interest on the council's Medium compliance descriptor [history:scoring_method].

**Evidence.**

- [rule:CPR-84] clause App C row F (p.15): "Service Directors must ensure that a record of the reasons for the choice of provider is maintained on the individual’s case notes."
- [rule:CPR-85] clause App C note (p.15): "In the interests of clarity where an exemption is applied all contracts with an annual or total value of more than the Threshold must be approved by the relevan…"
- [metric:$.tests.split_purchases.care_or_education_placement.windows] = **194**, Split-purchase windows in the placement tag
- [history:AUD-18] Purchase of Residential and Nursing Care Provision audit (opinion as printed) (audit-completed-work-2025-26-q3.pdf, p.1)

**Proposed focus.** Test a sample of placements for the recorded reasons for the choice of provider on the case notes and board approval where required.  
**Sample source:** ``

### R-08: Waivers and exceptions to the Rules

**Theme:** Waivers and exceptions (approvals at each band, written exception reports)  
**Score:** 6 (Moderate; band Moderate)

**Risk.** Waivers and exceptions require advance approval and a written exception report; these records are not observable in published spend; tested from council records.

**Likelihood 2 (Unlikely).** Base 2: the waiver approval and exception report controls are not observable in published spend [rule:CPR-24] [rule:CPR-30].

**Impact 3 (Medium; driving column: compliance).** If a waiver was granted without the required approval and report, the consequence is a breach of the exception requirements [rule:CPR-30] [rule:CPR-31], a reasonable possibility of challenge on the council's Medium compliance descriptor [history:scoring_method].

**Evidence.**

- [rule:CPR-24] clause 7.3 (p.6): "Only the Monitoring Officer and/or the S.151 Officer may grant a waiver or an exception to these Rules, subject to exception values and delegation thresholds de…"
- [rule:CPR-30] clause 7.5.2 (p.6): "for any contract where the requirement to hold a competitive process is not excluded by the Procurement Legislation, be subject to a written exception report to…"
- [rule:CPR-31] clause 7.5.3 (p.7): "be subject to approval by the S.151 Officer who shall record they have considered the reasons for the waiver and that they are satisfied that the circumstances …"

**Proposed focus.** Can wait: no data indicator points to this control; if included, test the waiver log for advance approval, a written exception report and the S.151 Officer's recorded approval.  
**Sample source:** ``

### R-10: Grants that may be procurements

**Theme:** Grants (tagged in the data; check whether any grant is really a procurement)  
**Score:** 6 (Moderate; band Moderate)

**Risk.** Some high-value suppliers are paid mainly under the grant tag, a prompt to check whether any grant is in substance a purchase of services that the Rules would require to be competed.

**Likelihood 2 (Unlikely).** Base 2: the high-value supplier test shows 162 suppliers dominated by the grant tag [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers], which is an exempt or non-procurement tag.

**Impact 3 (Medium; driving column: compliance).** If a grant were really a procurement, the consequence is a requirement let without the competition the Rules require [rule:CPR-72] [rule:CPR-15], a reasonable possibility of challenge on the council's Medium compliance descriptor [history:scoring_method].

**Evidence.**

- [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers] = **162**, High-value suppliers dominated by the grant tag
- [metric:$.population.tags.grant.rows] = **656**, Payments tagged as grants
- [rule:CPR-72] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"

**Proposed focus.** Can wait: the only indicator is in the grant tag; if included, review the grant agreements for the largest grant recipients to confirm each is a grant and not a purchase of services.  
**Sample source:** `high-value-suppliers.csv`


## Limitations and data gaps

- The population is published payment files above the publication threshold only, so split-purchase, clustering and duplicate counts are lower bounds.
- The data covers 3 months; every annualised figure is an estimate using the annualisation factor 4.
- The statutory procurement thresholds are null in the rules until the auditor supplies them, so every above-Threshold band test was skipped.
- Notice matching is by supplier name; no matching notice found is a prompt to check the contract register, not evidence of an award without competition.
- Payment dates are payment-run dates shared by many rows, not invoice dates, so split-purchase windows are approximate.
- Tags are assigned by keyword; a payment tagged as a placement, grant or premises cost may be mis-tagged.
- History gaps: the findings behind the procurement-related audit opinions, the agreed actions and the strategic risk register are not in the papers (history gaps procurement-audit-findings, agreed-actions-not-itemised, strategic-risk-register), so no repeat-finding uplift could be applied.

## Auditor decisions

Read from `outputs/auditor-comments.md` dated 2026-11-30. Undecided risks are not listed.

| ID | Decision | Comment | Applied as |
|---|---|---|---|
| R-01 | approve | Investigate potential systematic threshold avoidance. | kept as rated |
| R-02 | approve | High risk of circumventing competitive procurement requirements. | kept as rated |
| R-03 | amend | Change focus to include high-value agency-staff suppliers with no matching contract notice because approximately £1.28 million across 14 payments warrants investigation. Add a separate agency-staff sample while retaining the existing general procurement sample. Verify valid contracts, framework agreements and applicable approvals before concluding non-compliance. Retain likelihood 3 and impact 4. | amended |
| R-04 | approve | Verify contract extensions and renewal arrangements. | kept as rated |
| R-05 | approve | Investigate approved contract variations and potential overspending. | kept as rated |
| R-06 | approve | Retain impact 4 because repeated payments may represent legitimate recurring charges rather than actual financial losses. | kept as rated |
| R-07 | amend | Bring into scope and increase likelihood from 2 to 3 because potential split-purchase patterns were identified among care and education placements. Retain impact 3. This amendment has already been applied in revision 1 and must not be applied a second time. | amended |
| R-08 | approve | Retain outside the standalone audit scope because T-01.1 and T-02.2 already verify individual waivers where relied upon. Acknowledge that the completeness of the waiver register and wider waiver patterns remain untested. | kept as rated |
| R-09 | approve | Retain the existing risk score and scope because of the potentially significant impact of unauthorized high-value decisions. | kept as rated |
| R-10 | approve | Retain outside scope and consider for future review. | kept as rated |
