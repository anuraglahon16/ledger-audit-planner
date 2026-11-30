# Procurement audit planning: risk register

*Generated 2026-11-29T00:00:00Z from `rules.json`, `analytics.json`, `history.json` via `risk-ratings.json`. Status: REVISION 1 for auditor sign-off. Every rating below cites a rule, a named metric or a history item; all figures are inserted from analytics.json by the builder.*

*Revision 1, following auditor comments dated 2026-11-29. Changed: R-09 (amended).*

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
| Extreme | 15 -25 | Add to Corporate Risk Register and mitigation action. |
| Medium - High | 8-12 | Seek assurance that identified controls are effective |
| Moderate | 4-6 | None |
| Low | Up to 3 | None |

> The risk management strategy states the corporate-register threshold two ways (see history D-01): Figure 4 reads it as a score threshold, while Table 4 attaches the escalation to the Extreme band; the register marks the Figure 4 reading and the auditor should confirm which applies.

> Figure 4 corporate-register rule: score ≥ 9. Marked per risk below as "CRR rule".

## Summary

| ID | Risk | L | I | Score | Matrix label | Band | CRR rule | Recommend in scope |
|---|---|---|---|---|---|---|---|---|
| R-02 | Possible split purchases below competition thresholds | 4 | 4 | 16 | Extreme | Extreme | yes | yes |
| R-01 | Payments clustering just below quotation and tender thresholds | 4 | 3 | 12 | High | Medium - High | yes | yes |
| R-06 | Candidate duplicate payments | 3 | 4 | 12 | High | Medium - High | yes | yes |
| R-03 | High-value suppliers with no matching contract notice found | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-04 | Spend with suppliers whose notices have all expired | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-05 | Spend running above the awarded contract value | 3 | 3 | 9 | High | Medium - High | yes | yes |
| R-09 | Key Decision and delegated approvals at the higher bands | 2 | 4 | 8 | High | Medium - High | no | yes |
| R-08 | Waivers and exceptions to the competitive process | 2 | 3 | 6 | Moderate | Moderate | no | no |
| R-10 | Grants that may be procurement | 2 | 3 | 6 | Moderate | Moderate | no | no |
| R-07 | Record of reasons for the choice of placement provider | 2 | 2 | 4 | Moderate | Moderate | no | no |

## Risks

### R-02: Possible split purchases below competition thresholds

**Theme:** Split purchases below competition thresholds (the anti-avoidance rule)  
**Score:** 16 (Extreme; band Extreme)

**Risk.** Groups of payments to the same supplier within a short window sum above a competition threshold while each payment sits below it, an indicator to investigate against the anti-avoidance rule.

**Likelihood 4 (Almost Certain).** Base 4: the split-purchase test flags 89 windows in general procurement [metric:$.tests.split_purchases.general_procurement.windows] against the anti-avoidance rule [rule:CPR-11], and the independent clustering test shows 9 general procurement payments just below the tender threshold [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement].

**Impact 4 (Major; driving column: compliance).** Some flagged windows sum past the Key Decision band (5 general procurement windows) [metric:$.tests.split_purchases.t_500000.general_procurement_windows], where disaggregation would expose the council to Procurement Legislation challenge, the High possibility on the council's Major descriptor [rule:CPR-11].

**Evidence.**

- [metric:$.tests.split_purchases.general_procurement.windows] = **89**, Split-purchase windows in general procurement
- [metric:$.tests.split_purchases.t_500000.general_procurement_windows] = **5**, General procurement windows summing past the Key Decision band
- [rule:CPR-11] clause 6.16 (p.5): "There shall be no artificial splitting or disaggregation of a contract to avoid the application of the provisions of the Procurement Legislation and/or these Ru…"

**Proposed focus.** For sampled windows, test whether the payments relate to one requirement that should have been procured as a whole, and whether the competition and approval route for the aggregate value was followed.  
**Sample source:** `split-purchases-windows.csv`

### R-01: Payments clustering just below quotation and tender thresholds

**Theme:** Quotes and tenders at the thresholds (threshold clustering)  
**Score:** 12 (High; band Medium - High)

**Risk.** General procurement payments cluster just below the quotation and tender thresholds in the Rules, an indicator to investigate whether the required number of quotes or tenders was sought.

**Likelihood 4 (Almost Certain).** Base 4: the clustering test finds 87 and 9 general procurement payments just below the two lower thresholds [metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement] [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement], and the independent split-purchase test points the same way with 89 general procurement windows [metric:$.tests.split_purchases.general_procurement.windows].

**Impact 3 (Medium; driving column: compliance).** If the quotation and tender controls fail the consequence is an internal Rules failure below the statutory threshold, a reasonable possibility of challenge on the council's Medium descriptor [rule:CPR-67] [rule:CPR-71].

**Evidence.**

- [metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement] = **87**, General procurement payments just below the lowest quotation threshold
- [metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement] = **9**, General procurement payments just below the tender threshold
- [rule:CPR-67] clause App B row B1 (p.12): "Invitations to quote must be sent via the Procurement Portal to at least three appropriate sources, including at least one SME* or VCSE* organisation and one lo…"
- [rule:CPR-71] clause App B row C (p.12): "Full competitive tender process applies and at least five written tenders must be sought via the Procurement Portal."

**Proposed focus.** For sampled payments in the band just below each threshold, test that the quotes or tenders required by the Rules were sought through the Portal and recorded, and that the evaluation and award record exists.  
**Sample source:** `threshold-clustering.csv`

### R-06: Candidate duplicate payments

**Theme:** Duplicate payments  
**Score:** 12 (High; band Medium - High)

**Risk.** Groups of payments share supplier, amount and date, an indicator to check whether any invoice was paid twice; many will be legitimate repeat charges.

**Likelihood 3 (Likely).** Base 3: the duplicate test finds 53 same-time and 34 different-time candidate groups in general procurement [metric:$.tests.duplicates.same_timestamp.general_procurement_groups] [metric:$.tests.duplicates.different_time.general_procurement_groups], one test giving one indicator.

**Impact 4 (Major; driving column: financial).** The repeat value of the candidate groups is high (2,565,426.19 same-time) [metric:$.tests.duplicates.same_timestamp.repeat_gbp], but as many repeats will be legitimate the plausible loss is placed at the council's Major descriptor rather than Critical.

**Evidence.**

- [metric:$.tests.duplicates.same_timestamp.general_procurement_groups] = **53**, Same-time candidate groups in general procurement
- [metric:$.tests.duplicates.different_time.general_procurement_groups] = **34**, Different-time candidate groups in general procurement
- [metric:$.tests.duplicates.same_timestamp.repeat_gbp] = **2,565,426.19**, Repeat value of same-time candidate groups
- [history:AUD-15] Accounts Payable audit (opinion as printed) (audit-completed-work-2025-26-q3.pdf, p.1)

**Proposed focus.** For sampled groups, test whether each payment matches a separate valid invoice, and test the accounts payable duplicate-detection control and recovery of any confirmed duplicate.  
**Sample source:** `duplicates-groups.csv`

### R-03: High-value suppliers with no matching contract notice found

**Theme:** High-value suppliers without evidence of a compliant award  
**Score:** 9 (High; band Medium - High)

**Risk.** For some high-value general procurement suppliers no matching contract notice was found; this is a prompt to check the contract register for a compliant award, not evidence of spend outside a contract.

**Likelihood 3 (Likely).** Base 3: the notice-matching test finds no notice for 168 general procurement suppliers [metric:$.tests.off_contract.no_notice_found_general_procurement] against the CDP notice rule [rule:CPR-68], as one indicator.

**Impact 3 (Medium; driving column: compliance).** If a high-value award was made without the required notice, the consequence is a reasonable possibility of successful challenge on the council's Medium descriptor [rule:CPR-68] [rule:CPR-70].

**Evidence.**

- [metric:$.tests.off_contract.no_notice_found_general_procurement] = **168**, General procurement suppliers with no matching notice found
- [metric:$.tests.off_contract.suppliers_tested] = **673**, High-value suppliers tested
- [rule:CPR-68] clause App B row B1 (p.12): "A contract notice must be published on the CDP"
- [rule:CPR-70] clause App B row B2 (p.12): "A contract notice must be published on the CDP"

**Proposed focus.** For sampled suppliers, trace spend to an entry on the contract register, the award record and the published notice; record where a framework or exemption explains the absence of a notice.  
**Sample source:** `high-value-suppliers.csv`

### R-04: Spend with suppliers whose notices have all expired

**Theme:** Spend with suppliers whose every notice has expired (extensions, App C)  
**Score:** 9 (High; band Medium - High)

**Risk.** Payments continue to suppliers whose every matched contract notice has expired, an indicator to check whether an extension was approved under the Rules.

**Likelihood 3 (Likely).** Base 3: the expired-notice test flags 7 suppliers paid after every matched notice expired [metric:$.tests.expired_notice_spend.suppliers] against the extension approval rule [rule:CPR-76], as one indicator.

**Impact 3 (Medium; driving column: compliance).** If extensions were made without the required approval, the consequence is a Rules failure with a reasonable possibility of challenge on the council's Medium descriptor [rule:CPR-76].

**Evidence.**

- [metric:$.tests.expired_notice_spend.suppliers] = **7**, Suppliers paid after all matched notices expired
- [rule:CPR-76] clause App C row D (p.14): "Approval of the S151 Officer"

**Proposed focus.** For sampled suppliers, test for an approved extension or a replacement award covering the payment dates, and for the approvals App C requires.  
**Sample source:** `expired-notice-spend.csv`

### R-05: Spend running above the awarded contract value

**Theme:** Spend above the awarded value (variations, App C)  
**Score:** 9 (High; band Medium - High)

**Risk.** Annualised spend with some suppliers runs above the annual rate of the awarded value, an indicator to check whether a variation was approved.

**Likelihood 3 (Likely).** Base 3: the spend-versus-award test flags 12 suppliers whose spend rate exceeds the award rate [metric:$.tests.spend_vs_award.flagged] against the variation approval rule [rule:CPR-77], as one indicator.

**Impact 3 (Medium; driving column: compliance).** If variations were made without prior written approval and board approval, the consequence is a Rules failure with a reasonable possibility of challenge on the council's Medium descriptor [rule:CPR-77] [rule:CPR-78].

**Evidence.**

- [metric:$.tests.spend_vs_award.flagged] = **12**, Suppliers with spend above the award rate
- [rule:CPR-77] clause App C row E (p.14): "For contract value below the Threshold prior written approval from the Monitoring Officer and S151 Officer is required."
- [rule:CPR-78] clause App C row E (p.14): "For contract value greater than the Threshold, approval of the relevant board, following the submission of an extension report to the relevant board with recomm…"

**Proposed focus.** For sampled contracts, test whether a variation or extension was approved before spend exceeded the awarded value, and whether the award value on the register is current.  
**Sample source:** `spend-vs-award.csv`

### R-09: Key Decision and delegated approvals at the higher bands

**Theme:** Key Decision and delegated-authority approvals at the higher bands (App A)  
**Score:** 8 (High; band Medium - High)

**Auditor override.** This score was set by the auditor at the gate (see `outputs/auditor-comments.md`); the justification below quotes the decision and keeps its own citations.

**Risk.** Whether higher-value awards were approved as Key Decisions or by the Executive as App A requires is not observable in published spend; tested from council records.

**Likelihood 2 (Unlikely).** Auditor amendment: "Bring into scope, retaining the existing risk score". Base 2, unchanged: the approval route is rule-only and the data cannot see it [rule:CPR-64] [rule:CPR-65], and the clustering test finds 0 payments just below the Key Decision band [metric:$.tests.threshold_clustering.t_500000.payments].

**Impact 4 (Major; driving column: compliance).** An award at the higher bands without the required Key Decision is a governance failure with a high possibility of challenge on the council's Major descriptor [rule:CPR-04] [rule:CPR-64].

**Evidence.**

- [rule:CPR-04] clause 4.3 (p.3): "Any contract award with a value over £500,000 is a Key Decision of the Council."
- [rule:CPR-64] clause App A row 3 (p.11): "The award of these contracts shall be a Key Decision delegated to the relevant Service Director in consultation with the relevant Portfolio Holder (following re…"
- [rule:CPR-65] clause App A row 4 (p.11): "Contracts with a value in excess of £2.5million shall require Executive approval, which may be given as below."
- [metric:$.tests.threshold_clustering.t_500000.payments] = **0**, Payments just below the Key Decision band

**Proposed focus.** Brought into scope by the auditor at the gate (score unchanged): test the largest awards for the Key Decision record and the App A approver.  
**Sample source:** ``

### R-08: Waivers and exceptions to the competitive process

**Theme:** Waivers and exceptions (approvals at each band, written exception reports)  
**Score:** 6 (Moderate; band Moderate)

**Risk.** Whether waivers and exceptions were documented, reported in advance and approved at the right level is not observable in published spend; tested from council records.

**Likelihood 2 (Unlikely).** Base 2: the waiver and exception controls are rule-only and the data cannot see them [rule:CPR-21] [rule:CPR-26] [rule:CPR-27].

**Impact 3 (Medium; driving column: compliance).** An unapproved exception removes competition, a reasonable possibility of successful challenge on the council's Medium descriptor [rule:CPR-19].

**Evidence.**

- [rule:CPR-19] clause 7.2 (p.6): "Subject to 7.4 the requirement for the Council to conduct a competitive purchasing process, contracts with a value of more than £24,999.99, may be excepted or w…"
- [rule:CPR-21] clause 7.3 (p.6): "Only the Monitoring Officer and/or the S.151 Officer may grant a waiver or an exception to these Rules, subject to exception values and delegation thresholds de…"
- [rule:CPR-26] clause 7.5.1 (p.6): "be fully documented;"
- [rule:CPR-27] clause 7.5.2 (p.6): "for any contract where the requirement to hold a competitive process is not excluded by the Procurement Legislation, be subject to a written exception report to…"

**Proposed focus.** Can wait: likelihood is below the in-scope level; if included, test the waiver log against approvals and advance exception reports, prioritising any sampled R-01 or R-02 items explained by a waiver.  
**Sample source:** ``

### R-10: Grants that may be procurement

**Theme:** Grants (tagged in the data; check whether any grant is really a procurement)  
**Score:** 6 (Moderate; band Moderate)

**Risk.** Some high-value suppliers are paid mainly under the grant tag; whether any of these is in substance a purchase of services that should follow the Rules is a prompt to check.

**Likelihood 2 (Unlikely).** Base 2: the high-value supplier test flags items only in the grant tag (162 suppliers) [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers].

**Impact 3 (Medium; driving column: compliance).** A purchase classed as a grant would bypass the quotation and tender rules, a reasonable possibility of challenge on the council's Medium descriptor [rule:CPR-66].

**Evidence.**

- [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.suppliers] = **162**, High-value suppliers paid mainly as grants
- [metric:$.tests.high_value_suppliers.by_dominant_tag.grant.total_gbp] = **9,984,078.96**, Spend with those suppliers
- [rule:CPR-66] clause App B row A (p.12): "At least one quote must be sought from an appropriate source."

**Proposed focus.** Can wait: likelihood is below the in-scope level; if included, review the grant agreements of the largest grant-tagged suppliers for deliverables that make them a purchase.  
**Sample source:** `high-value-suppliers.csv`

### R-07: Record of reasons for the choice of placement provider

**Theme:** Care and education placements and their exemption  
**Score:** 4 (Moderate; band Moderate)

**Risk.** The record of the reasons for the choice of placement provider is not observable in published spend; tested from council records.

**Likelihood 2 (Unlikely).** Base 2: the case-note record is a rule-only control [rule:CPR-79], and the split-purchase test flags windows only in the exempt placement tag (194 windows) [metric:$.tests.split_purchases.care_or_education_placement.windows].

**Impact 2 (Minor; driving column: compliance).** A missing case-note record is a record-keeping failure, a low possibility of challenge on the council's Minor descriptor [rule:CPR-79].

**Evidence.**

- [rule:CPR-79] clause App C row F (p.15): "Service Directors must ensure that a record of the reasons for the choice of provider is maintained on the individual’s case notes."
- [metric:$.tests.split_purchases.care_or_education_placement.windows] = **194**, Split-purchase windows in the placement tag
- [history:RT-02] Strategic risk theme: high demand in social care (risk-management-strategy-2024-27.pdf, p.12)
- [history:AUD-18] Purchase of Residential and Nursing Care Provision audit (opinion as printed) (audit-completed-work-2025-26-q3.pdf, p.1)

**Proposed focus.** Can wait: likelihood and impact are both below the in-scope level; if included, test a sample of placements for a recorded reason for the choice of provider.  
**Sample source:** ``


## Limitations and data gaps

- The population is the published payment files, which cover only payments above the publication threshold, so every count is a lower bound; the population holds 8,534 payments over 3 months.
- Annualised figures are estimates scaled from the months covered (factor 4), not a full year of spend.
- Statutory thresholds are null in rules.json until the auditor supplies them with a source, so every above-Threshold test was skipped and no risk is rated on above-Threshold exposure from the data.
- Notice matching is by supplier name against published notices; a missing match is a prompt to check the contract register, not evidence of spend outside a contract.
- History records no planned audits (gap planned-audit-list) and no itemised open agreed actions (gap open-agreed-actions), so overlap with planned work and outstanding procurement actions cannot be checked.
- History prints only titles and opinions for past audits (gap procurement-audit-findings-detail), and no past procurement audit carries an adverse opinion, so no repeat-finding uplift was applied.
- The council's scoring method carries recorded discrepancies on band naming, the Medium impact score and overlapping financial bands (history D-02, D-03, D-04), and on the corporate-register threshold (history D-01); none is resolved here.

## Auditor decisions

Read from `outputs/auditor-comments.md` dated 2026-11-29. Undecided risks are not listed.

| ID | Decision | Comment | Applied as |
|---|---|---|---|
| R-01 | approve | Investigate potential systematic threshold avoidance. | kept as rated |
| R-02 | approve | High risk of circumventing competitive procurement requirements. | kept as rated |
| R-03 | approve | Verify whether valid contracts exist before concluding non-compliance. | kept as rated |
| R-04 | approve | Verify contract extensions and renewal arrangements. | kept as rated |
| R-05 | approve | Investigate approved contract variations and potential overspending. | kept as rated |
| R-06 | approve | Potential financial loss requires investigation. | kept as rated |
| R-07 | approve | Retain outside scope due to lower relative risk. | kept as rated |
| R-08 | approve | Retain outside the current audit scope. | kept as rated |
| R-09 | amend | Bring into scope, retaining the existing risk score, because of the potentially significant impact of unauthorized high-value decisions. | amended |
| R-10 | approve | Retain outside scope and consider for future review. | kept as rated |
