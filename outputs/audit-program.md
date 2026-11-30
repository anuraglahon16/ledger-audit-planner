# Audit program

*Generated 2026-11-30T00:00:00Z by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 2), `auditor-comments.md` by Anurag Lahon dated 2026-11-30, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

8 risks in scope, 19 controls, 20 tests, 161 sampled transactions. Samples are drawn by the builder from `analytics-full/` by the recipe stated under each test, and every transaction is listed with its workbook row.


## R-09: Key Decision and higher-band approvals [12 (High; Medium - High (Amber))]

**Audit objective.** To confirm that general procurement spend summing into the Key Decision and Executive bands of App A was awarded with the Key Decision or Executive approval its value requires, before award, during the period.

**C-09.1. Expected control.** An award with a total contract value in App A row 3 is taken as a Key Decision of the Council, delegated to the relevant Service Director in consultation with the relevant Portfolio Holder, following recommendation by the relevant Executive Director, S151 officer and Monitoring Officer, with a written report approved by the relevant board, made in accordance with the Call-In and Forward Plan procedures. [CPR-04, CPR-68] Owner: relevant Service Director in consultation with the relevant Portfolio Holder; relevant board.

**T-09.1. Test.** For each sampled window summing into the Key Decision band, obtain the contract or contracts behind its payments and their total value, and identify the App A band. For a row 3 value, obtain the Key Decision record, the board-approved written report and the Forward Plan entry; compare the decision maker and date with App A row 3 and the award date. Pass if the payments rest on a contract whose award was taken as a Key Decision by the relevant Service Director in consultation with the Portfolio Holder, following the recommendation of the relevant Executive Director, S151 officer and Monitoring Officer, on a board-approved written report, in accordance with the Call-In and Forward Plan procedures (a Forward Plan entry is on file), before award; or if the payments are shown to rest on separate contracts each approved at its own App A band. Apply the same row 3 step, with no further payments pulled, to each supplier drawn in T-03.1, T-03.3 or T-05.1 whose contract value may fall in App A row 3: obtain the Key Decision record, the board-approved written report and the Forward Plan entry, and pass on the same conditions. [CPR-04, CPR-68, metric:$.tests.split_purchases.t_500000.general_procurement_windows]  
**Evidence to inspect:** Contract and total contract value, Key Decision record, board report and minute, Forward Plan entry, Call-In record, the Executive Director, S151 officer and Monitoring Officer recommendation, and purchase orders and invoices for the sampled payments.  
**Sample:** 5 items from `split-purchases-windows.csv`, where threshold = 500000.0, dominant_tag = general_procurement, largest window_total first, largest 3 payments per item, (only 5 available); 15 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:709` | 2026-05-05 | VolkerHighways Ltd | £311,353.42 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:711` | 2026-05-26 | VolkerHighways Ltd | £200,305.25 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:702` | 2026-05-13 | VolkerHighways Ltd | £195,844.36 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:684` | 2026-06-22 | VolkerHighways Ltd | £366,872.38 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:699` | 2026-06-08 | VolkerHighways Ltd | £329,988.88 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:701` | 2026-06-09 | VolkerHighways Ltd | £307,338.45 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:619` | 2026-07-15 | VolkerHighways Ltd | £195,182.14 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:795` | 2026-07-14 | VolkerHighways Ltd | £161,847.24 | Environment |
| 3 | `Over500_2026_P04_-_published.xlsx:3308` | 2026-07-15 | VolkerHighways Ltd | £101,925.86 | Environment |
| 4 | `Over500_2026_P02_-_published.xlsx:823` | 2026-05-13 | RUSKIN MILL TRUST | £179,236.76 | Adult Social Care |
| 4 | `Over500_2026_P02_-_published.xlsx:1822` | 2026-05-13 | RUSKIN MILL TRUST | £151,859.86 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:802` | 2026-06-02 | RUSKIN MILL TRUST | £122,817.82 | Adult Social Care |
| 5 | `Over500_2026_P02_-_published.xlsx:473` | 2026-05-27 | SoftwareONE UK Ltd | £375,697.68 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P02_-_published.xlsx:474` | 2026-05-27 | SoftwareONE UK Ltd | £85,871.04 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P02_-_published.xlsx:653` | 2026-05-27 | SoftwareONE UK Ltd | £59,650.56 | Transformation, Customer & ICT |

**C-09.2. Expected control.** A contract with a value in App A row 4 has Executive approval, and the Executive receives quarterly reports of contracts being procured that seek its delegated authority to award. [CPR-69, CPR-70] Owner: Executive.

**T-09.2. Test.** For each window drawn in T-09.1, and each supplier drawn in T-03.1, T-03.3, T-04.1 and T-05.1, whose contract value may fall in App A row 4, obtain the Executive minute approving the award and the quarterly Executive report listing the contract; compare their dates with the award date. Pass if the Executive approved the contract, or delegated authority to award it through a quarterly report, before award. [CPR-69, CPR-70]  
**Evidence to inspect:** Executive minutes, quarterly Executive procurement reports and the award record.  
**Sample:** Examines Executive approvals for the windows drawn in T-09.1 and the suppliers drawn in T-03.1, T-03.3, T-04.1 and T-05.1 whose contracts may fall in App A row 4; no further payments are pulled.

**C-09.3. Expected control.** Every contract rests on a decision of the Council, the Executive or a decision maker within the Scheme of Delegation, and where the Service Director lacks delegated authority, approval under Appendix A is obtained before award (for App A row 2, a written report approved by the relevant board). [CPR-02, CPR-05, CPR-67] Owner: the decision maker set out in Appendix A.

**T-09.3. Test.** For each window drawn in T-09.1, obtain the delegated-decision record behind each contract; compare the decision maker with the Scheme of Delegation and Appendix A for the contract value, and for an App A row 2 value obtain the board-approved written report. Pass if the decision maker had authority for the contract value and the required approval predates the award. [CPR-02, CPR-05, CPR-67]  
**Evidence to inspect:** Delegated-decision record, the Scheme of Delegation and any board-approved written report.  
**Sample:** Examines the decision records for the windows drawn in T-09.1; no further payments are pulled.


## R-02: Possible split purchases below competition thresholds [16 (Extreme; Extreme (Red))]

**Audit objective.** To confirm that general procurement requirements were not split, and were procured and approved through the route for their aggregated value, during the period.

**C-02.1. Expected control.** Contracts are not artificially split or disaggregated to avoid the Procurement Legislation or the Rules; the value of a requirement is assessed as a whole before the route is chosen. The Rules name no owner for this control. [CPR-15]

**T-02.1. Test.** For each sampled window (one window per supplier, largest window total first), obtain the purchase orders, requisitions, invoices and narratives for every payment in the window's row_ids, vouching the drawn transactions in detail; compare the goods or services, the requisitioning officer and the dates to decide whether the payments form one requirement. Apply the same step, with no further payments pulled, to the Key Decision band windows drawn in T-09.1. Pass if the payments relate to genuinely separate requirements, or were procured as one requirement whose whole value was assessed before a single quote, tender or call-off. [CPR-15, metric:$.tests.split_purchases.general_procurement.windows]  
**Evidence to inspect:** Purchase orders, requisitions and invoices for every payment in each sampled window's row_ids (the drawn transactions are the vouched items); the contract or call-off record for the supplier.  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = general_procurement, largest window_total first, largest 3 payments per item, one item per supplier_norm, excluding suppliers and rows already drawn in T-09.1; 30 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:1415` | 2026-07-15 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 1 | `Over500_2026_P04_-_published.xlsx:680` | 2026-07-29 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 1 | `Over500_2026_P04_-_published.xlsx:869` | 2026-07-15 | WEST BERKSHIRE MENCAP | £12,370.88 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:649` | 2026-07-08 | PURLEY PARK TRUST LTD | £10,156.00 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:847` | 2026-07-08 | PURLEY PARK TRUST LTD | £9,702.44 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:806` | 2026-07-08 | PURLEY PARK TRUST LTD | £9,665.00 | Adult Social Care |
| 3 | `Over500_2026_P03_-_published.xlsx:13` | 2026-06-01 | The Better Group Ltd | £24,088.98 | Children's Social Care |
| 3 | `Over500_2026_P03_-_published.xlsx:2397` | 2026-06-01 | The Better Group Ltd | £22,361.26 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:9` | 2026-05-28 | The Better Group Ltd | £20,457.43 | Adult Social Care |
| 4 | `Over500_2026_P04_-_published.xlsx:450` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,615.23 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:452` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,483.38 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:183` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £8,226.54 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:284` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £3,120.00 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:424` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,940.00 | Education & SEND |
| 5 | `Over500_2026_P02_-_published.xlsx:427` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,925.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:735` | 2026-07-13 | Roadside Technologies Ltd | £21,000.00 | Environment |
| 6 | `Over500_2026_P04_-_published.xlsx:733` | 2026-07-13 | Roadside Technologies Ltd | £11,188.22 | Environment |
| 6 | `Over500_2026_P04_-_published.xlsx:1287` | 2026-07-13 | Roadside Technologies Ltd | £10,298.22 | Environment |
| 7 | `Over500_2026_P03_-_published.xlsx:269` | 2026-06-12 | Newbury & District Ltd | £14,852.00 | Environment |
| 7 | `Over500_2026_P03_-_published.xlsx:268` | 2026-06-01 | Newbury & District Ltd | £13,826.61 | Environment |
| 7 | `Over500_2026_P02_-_published.xlsx:440` | 2026-05-19 | Newbury & District Ltd | £12,907.01 | Environment |
| 8 | `Over500_2026_P02_-_published.xlsx:404` | 2026-05-26 | BROADWAY CARS | £4,015.38 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:412` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:416` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 9 | `Over500_2026_P03_-_published.xlsx:440` | 2026-06-16 | Elior UK PLC | £23,516.69 | Adult Social Care |
| 9 | `Over500_2026_P03_-_published.xlsx:433` | 2026-06-17 | Elior UK PLC | £18,592.30 | Adult Social Care |
| 9 | `Over500_2026_P04_-_published.xlsx:983` | 2026-07-15 | Elior UK PLC | £18,219.82 | Adult Social Care |
| 10 | `Over500_2026_P03_-_published.xlsx:649` | 2026-06-18 | Triple Value Impact | £24,244.00 | Chief Executive |
| 10 | `Over500_2026_P03_-_published.xlsx:641` | 2026-06-17 | Triple Value Impact | £13,275.00 | Chief Executive |
| 10 | `Over500_2026_P03_-_published.xlsx:2393` | 2026-06-17 | Triple Value Impact | £13,110.00 | Chief Executive |

**C-02.2. Expected control.** Where the aggregated value of a requirement is in the App B quotation band, invitations to quote are sent via the Procurement Portal to at least three appropriate sources and a contract notice is published on the CDP; works, concession and light touch requirements above the full-tender value in App B row C go to a full competitive tender with at least five written tenders sought via the Portal. [CPR-72, CPR-73, CPR-74, CPR-75, CPR-76]

**T-02.2. Test.** For each window drawn in T-02.1 or T-09.1 that T-02.1 judged to be one requirement, obtain the quotation or tender record; compare the number of sources invited through the Portal, the CDP notice and the procurement route with the App B row for the window's aggregated value. Pass if at least three appropriate sources were invited via the Portal and a CDP notice was published (or, for works above the App B row C value, at least five written tenders were sought), or a valid waiver covers the purchase. A waiver counts only if it was sought in advance and granted by the Monitoring Officer and/or the S151 Officer, has the S151 Officer's recorded approval that the reasons were considered and the circumstances are genuinely exceptional, is fully documented with the reasons for proceeding without a competitive process recorded in writing, was backed by a written exception report submitted in advance to the relevant board, and had the approvals for its value band (both possible routes are recorded while the Threshold is null). Record any waiver relied on, with each of these elements, so the reliance is visible to the auditor. For each waiver or exception relied on, record which clause it was granted under: clause 7.3 (granted by the Monitoring Officer and/or the S151 Officer) or clause 7.2.2 (an exception by the relevant Executive Director and/or the Chief Executive, with the reasons recorded in writing, subject to 7.4). Test each against that clause's own requirements and the 7.5 conditions. Because the Rules let both clauses grant exceptions while clause 7.3 says only the Monitoring Officer and/or the S151 Officer may, report a clause 7.2.2 exception to the auditor as a point on that conflict, not as an automatic pass or fail. [CPR-72, CPR-73, CPR-74, CPR-75, CPR-76, CPR-24, CPR-25, CPR-26, CPR-27, CPR-30, CPR-31, CPR-32, CPR-29, CPR-28, CPR-23, metric:$.tests.split_purchases.t_25000.general_procurement_windows]  
**Evidence to inspect:** Procurement Portal invitation log, quotes or tenders received, the CDP notice and the evaluation record for each window judged to be one requirement; any waiver relied on, its documentation and written reasons, its exception report and its approvals.  
**Sample:** Examines the procurement record of the windows already drawn in T-02.1 and T-09.1; no further payments are pulled.

**C-02.3. Expected control.** The award of the aggregated requirement is made by the decision maker App A sets for its total value, and where the Service Director lacks delegated authority, approval under Appendix A is obtained before award. [CPR-05, CPR-66, CPR-67] Owner: the decision maker set out in Appendix A.

**T-02.3. Test.** For each window drawn in T-02.1 that T-02.1 judged to be one requirement, identify the App A band of its aggregated value and obtain the award decision; compare the decision maker and date with App A. Pass if the decision maker App A names for that band made the award, with any board-approved report App A requires, before the award was made. [CPR-05, CPR-66, CPR-67]  
**Evidence to inspect:** Delegated-decision record, board report or nomination in writing for each window judged to be one requirement.  
**Sample:** Examines the award decision of the windows already drawn in T-02.1; no further payments are pulled.


## R-01: Payments clustering just below quotation thresholds [12 (High; Medium - High (Amber))]

**Audit objective.** To confirm that the quotation procedures the Rules require operated for general procurement payments falling just below the quotation thresholds during the period.

**C-01.1. Expected control.** Requirements with a total value in the App B quotation band are put to at least three appropriate sources via the Procurement Portal (row B1 for goods and services, row B2 for works, concession and light touch), with a contract notice published on the CDP. [CPR-72, CPR-73, CPR-74, CPR-75]

**T-01.1. Test.** For each sampled payment just below the three-quote band, obtain the purchase order and the total value of the requirement behind it; compare the total with the App B bands. Pass if the requirement's total is genuinely below the band, or the Portal log shows at least three appropriate sources invited and a CDP notice was published, or a valid waiver covers the purchase. A waiver counts only if it was sought in advance and granted by the Monitoring Officer and/or the S151 Officer, has the S151 Officer's recorded approval that the reasons were considered and the circumstances are genuinely exceptional, is fully documented with the reasons for proceeding without a competitive process recorded in writing, was backed by a written exception report submitted in advance to the relevant board, and had the approvals for its value band (both possible routes are recorded while the Threshold is null). Record any waiver relied on, with each of these elements, so the reliance is visible to the auditor. Most payments in this band belong to suppliers already drawn in T-09.1 or T-02.1, which the builder excludes: apply the same step, with no further payments pulled, to those suppliers' payments in this band, so every general procurement payment just below the three-quote band is tested. For each waiver or exception relied on, record which clause it was granted under: clause 7.3 (granted by the Monitoring Officer and/or the S151 Officer) or clause 7.2.2 (an exception by the relevant Executive Director and/or the Chief Executive, with the reasons recorded in writing, subject to 7.4). Test each against that clause's own requirements and the 7.5 conditions. Because the Rules let both clauses grant exceptions while clause 7.3 says only the Monitoring Officer and/or the S151 Officer may, report a clause 7.2.2 exception to the auditor as a point on that conflict, not as an automatic pass or fail. [CPR-72, CPR-73, CPR-74, CPR-75, CPR-24, CPR-25, CPR-26, CPR-30, CPR-31, CPR-32, CPR-29, CPR-28, CPR-23, metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement]  
**Evidence to inspect:** Purchase order, quote record, Procurement Portal invitation log and CDP notice for the requirement behind each sampled payment; any waiver relied on, its documentation and written reasons, its exception report and its approvals.  
**Sample:** 2 items from `threshold-clustering.csv`, where threshold = 25000.0, tag = general_procurement, largest Net amount first, excluding suppliers and rows already drawn in T-09.1, T-02.1, (only 2 available); 2 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:560` | 2026-05-12 | DevComms South East Ltd | £24,227.07 | Development & Housing |
| 2 | `Over500_2026_P03_-_published.xlsx:396` | 2026-06-10 | BookingLab Limited | £24,000.00 | Transformation, Customer & ICT |

**C-01.2. Expected control.** Requirements with a total value in App B row A are supported by at least one quote sought from an appropriate source. [CPR-71]

**T-01.2. Test.** The sample takes one payment per supplier, largest first. For each sampled payment just below the one-quote band, obtain the purchase order and any related orders for the same requirement; compare the requirement's total value with App B row A. Pass if the total is genuinely below row A, or at least one quote from an appropriate source is on file for the requirement. Apply the same step, with no further payments pulled, to each sampled supplier's other payments in the band, testing repeated round-sum payments to one supplier together as a possible single requirement above App B row A. [CPR-71, metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement]  
**Evidence to inspect:** Purchase orders, related orders for the same requirement, and the quote on file.  
**Sample:** 10 items from `threshold-clustering.csv`, where threshold = 1000.0, tag = general_procurement, largest Net amount first, one item per supplier_norm, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1; 10 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:34` | 2026-05-08 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:449` | 2026-05-27 | PREPAID FINANCIAL SERVICES | £1,000.00 | Development & Housing |
| 3 | `Over500_2026_P02_-_published.xlsx:538` | 2026-05-13 | Becky Turner | £1,000.00 | Adult Social Care |
| 4 | `Over500_2026_P02_-_published.xlsx:662` | 2026-05-06 | H F Limited | £1,000.00 | Finance, Property & Procurement |
| 5 | `Over500_2026_P03_-_published.xlsx:651` | 2026-06-15 | MOTOFIX ACCIDENT REPAIR CENTRE LTD | £1,000.00 | Finance, Property & Procurement |
| 6 | `Over500_2026_P04_-_published.xlsx:535` | 2026-07-16 | BCJD Ltd | £1,000.00 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:613` | 2026-07-16 | ALAN FULLER | £1,000.00 | Community Services |
| 8 | `Over500_2026_P03_-_published.xlsx:209` | 2026-06-04 | Sikandar Hayat t/a Prompt Cars | £996.43 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:341` | 2026-05-01 | Go Green Taxis Ltd | £995.95 | Education & SEND |
| 10 | `Over500_2026_P03_-_published.xlsx:17` | 2026-06-30 | PHF Training | £995.00 | Community Services |

**C-01.3. Expected control.** Quotes are evaluated against criteria notified in advance, the award goes to the most advantageous quote unless the relevant Service Director approved exceptional circumstances in advance, and the procurement documentation is kept for three years from award. [CPR-20, CPR-22, CPR-38] Owner: relevant Service Director.

**T-01.3. Test.** For each requirement drawn in T-01.1 or T-01.2 for which quotes were sought, obtain the retained procurement documentation; compare the criteria applied with those notified to bidders, and the award with the evaluation outcome. Pass if the documentation is kept, the criteria were notified in advance, and the award went to the most advantageous quote as evaluated or a Service Director's advance approval of exceptional circumstances is on file. [CPR-20, CPR-22, CPR-38]  
**Evidence to inspect:** Invitation documents stating the criteria, the evaluation record and the award record.  
**Sample:** Examines the evaluation and award records of the requirements already drawn in T-01.1 and T-01.2; no further payments are pulled.


## R-06: Possible duplicate payments [12 (High; Medium - High (Amber))]

**Audit objective.** To confirm that candidate duplicate general procurement payments in the period are either legitimate separate or recurring charges, or were detected and recovered.

**C-06.1. Expected control.** Accounts payable prevents and detects duplicate payments and recovers any duplicate found. The Rules name no owner and set no accounts payable control; they are cited only for the published record of every item of expenditure, which is the population this control is tested over. [CPR-07, history:AUD-15]

**T-06.1. Test.** For each sampled same-run candidate group, obtain the invoice behind every payment; compare invoice numbers, dates, amounts, service periods and the goods or services. Pass if each payment matches a separate valid invoice (including a legitimate recurring charge for a distinct period or delivery), or the duplicate was detected and recovered (credit note or refund on file). Record a recurring charge separately from a duplicate before any loss is quantified. This sample deliberately does not exclude suppliers drawn in earlier risks (none of its payments was drawn by an earlier test), so the largest candidate groups are tested even where an earlier test vouched other payments of the same supplier. The sample takes one group per supplier; apply the same step, with no further payments pulled, to the other same-run candidate groups of each sampled supplier. [CPR-07, metric:$.tests.duplicates.same_timestamp.general_procurement_groups, history:AUD-15]  
**Evidence to inspect:** Invoices, remittances and any credit notes or refunds for the sampled payments; the accounts payable duplicate-check report.  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = same_timestamp, tag = general_procurement, largest amount first, largest 3 payments per item, one item per supplier_norm; 21 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:810` | 2026-07-15 | WEST BERKSHIRE MENCAP | £10,458.80 | Adult Social Care |
| 1 | `Over500_2026_P04_-_published.xlsx:1418` | 2026-07-15 | WEST BERKSHIRE MENCAP | £10,458.80 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:601` | 2026-07-13 | Roadside Technologies Ltd | £9,103.64 | Environment |
| 2 | `Over500_2026_P04_-_published.xlsx:740` | 2026-07-13 | Roadside Technologies Ltd | £9,103.64 | Environment |
| 3 | `Over500_2026_P03_-_published.xlsx:752` | 2026-06-10 | PURLEY PARK TRUST LTD | £5,517.84 | Adult Social Care |
| 3 | `Over500_2026_P03_-_published.xlsx:2670` | 2026-06-10 | PURLEY PARK TRUST LTD | £5,517.84 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:2134` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 4 | `Over500_2026_P03_-_published.xlsx:2141` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 5 | `Over500_2026_P02_-_published.xlsx:833` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 5 | `Over500_2026_P02_-_published.xlsx:834` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 5 | `Over500_2026_P02_-_published.xlsx:836` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 6 | `Over500_2026_P04_-_published.xlsx:162` | 2026-07-21 | COMPASS EXECUTIVE CARS (UK) LTD | £2,178.00 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:171` | 2026-07-21 | COMPASS EXECUTIVE CARS (UK) LTD | £2,178.00 | Education & SEND |
| 7 | `Over500_2026_P03_-_published.xlsx:165` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 7 | `Over500_2026_P03_-_published.xlsx:334` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 8 | `Over500_2026_P03_-_published.xlsx:716` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 8 | `Over500_2026_P03_-_published.xlsx:2413` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 9 | `Over500_2026_P04_-_published.xlsx:160` | 2026-07-14 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £1,886.00 | Education & SEND |
| 9 | `Over500_2026_P04_-_published.xlsx:448` | 2026-07-14 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £1,886.00 | Education & SEND |
| 10 | `Over500_2026_P03_-_published.xlsx:645` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |
| 10 | `Over500_2026_P03_-_published.xlsx:646` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |

**T-06.2. Test.** For each sampled different-date candidate group, obtain the invoice behind every payment; compare invoice numbers, dates, amounts and service periods. Pass if each payment matches a separate valid invoice for a distinct delivery or period, or the duplicate was detected and recovered. Record a recurring charge separately from a duplicate before any loss is quantified. Apply the same step, with no further payments pulled, to the different-date candidate groups of suppliers already drawn in T-09.1, T-02.1, T-01.1, T-01.2 or T-06.1, which the builder excludes from this sample. [CPR-07, metric:$.tests.duplicates.different_time.general_procurement_groups]  
**Evidence to inspect:** Invoices, remittances and any credit notes or refunds for the sampled payments.  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = different_time, tag = general_procurement, largest amount first, largest 3 payments per item, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1; 21 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2160` | 2026-05-12 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 1 | `Over500_2026_P02_-_published.xlsx:2161` | 2026-05-13 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:8` | 2026-05-13 | Pavillion Publishing and Media Ltd | £9,084.60 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:643` | 2026-05-14 | Pavillion Publishing and Media Ltd | £9,084.60 | Executive Director People - Children's Services |
| 3 | `Over500_2026_P03_-_published.xlsx:459` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 3 | `Over500_2026_P03_-_published.xlsx:467` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 4 | `Over500_2026_P03_-_published.xlsx:427` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P03_-_published.xlsx:431` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P02_-_published.xlsx:202` | 2026-05-06 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 5 | `Over500_2026_P02_-_published.xlsx:203` | 2026-05-13 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 6 | `Over500_2026_P02_-_published.xlsx:233` | 2026-05-05 | Valley Cars | £2,004.00 | Education & SEND |
| 6 | `Over500_2026_P02_-_published.xlsx:234` | 2026-05-06 | Valley Cars | £2,004.00 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:128` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:129` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |
| 8 | `Over500_2026_P02_-_published.xlsx:754` | 2026-05-13 | AERO PROPERTY CONSULTANTS | £1,280.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:756` | 2026-05-13 | AERO PROPERTY CONSULTANTS | £1,280.00 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:192` | 2026-05-22 | CONNICK TREE CARE | £1,133.00 | Environment |
| 9 | `Over500_2026_P02_-_published.xlsx:196` | 2026-05-28 | CONNICK TREE CARE | £1,133.00 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:187` | 2026-05-11 | CONNICK TREE CARE | £1,009.40 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:188` | 2026-05-14 | CONNICK TREE CARE | £1,009.40 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:191` | 2026-05-21 | CONNICK TREE CARE | £1,009.40 | Environment |


## R-03: High-value suppliers with no matching contract notice [12 (High; Medium - High (Amber))]

**Audit objective.** To confirm that the contracts behind spend with high-value general procurement suppliers, and separately with high-value agency-staff suppliers, that have no matching published notice were let through a valid contract, framework call-off or other permitted arrangement, notified, recorded on the council's contract register and advertised as the Rules require during the period.

**C-03.1. Expected control.** The relevant Service Director formally notifies the Service Lead for Commissioning and Procurement of every contract award so that it is recorded on the Council Contract Register, and the council publishes that register. [CPR-41, CPR-09] Owner: relevant Service Director.

**T-03.1. Test.** For each sampled supplier, obtain the council's contract register entry and the award notification covering the sampled payments; compare the supplier, the service and the contract dates with the payments. Pass if a register entry covers the payments, or a Purchasing Scheme call-off (with the advice and the Monitoring Officer's prior written approval the Rules require) or an excluded-contract route with the Monitoring Officer's prior written approval explains the absence of a council notice. Apply the same step, with no further payments pulled, to every high-value general procurement supplier with no matching notice that an earlier test already drew (in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1 or T-06.2; the builder lists them as excluded in this sample line). Payees that are other councils are filtered out of the sample, consistent with the spend analysis excluding inter-authority payments as not procurement from the market. [CPR-41, CPR-09, CPR-34, CPR-80, CPR-78, metric:$.tests.off_contract.no_notice_found_general_procurement]  
**Evidence to inspect:** Council contract register entries, award notifications, Purchasing Scheme call-off records and approvals for each sampled supplier.  
**Sample:** 10 items from `high-value-suppliers.csv`, where match_class = none, dominant_tag = general_procurement, largest annualised_estimate first, 2 payments per supplier, excluding supplier_names matching /\b(council|cncl|borough)\b/, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2196` | 2026-05-27 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,201,856.40 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2146` | 2026-06-29 | VEOLIA ES WEST BERKSHIRE LTD (CHAPS ONLY) | £2,180,425.32 | Environment |
| 2 | `Over500_2026_P03_-_published.xlsx:2144` | 2026-06-25 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:2216` | 2026-06-03 | Millbrook Healthcare Limited | £1,141,918.00 | Finance, Property & Procurement |
| 3 | `Over500_2026_P02_-_published.xlsx:2200` | 2026-05-13 | Livity Life Ltd | £135,591.03 | Finance, Property & Procurement |
| 3 | `Over500_2026_P03_-_published.xlsx:3087` | 2026-06-17 | Livity Life Ltd | £127,886.78 | Finance, Property & Procurement |
| 4 | `Over500_2026_P04_-_published.xlsx:784` | 2026-07-10 | E W BEARD LTD | £64,202.50 | Education & SEND |
| 4 | `Over500_2026_P02_-_published.xlsx:674` | 2026-05-20 | E W BEARD LTD | £60,039.70 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:661` | 2026-06-08 | ANDY AND ES LIMITED | £59,335.72 | Education & SEND |
| 5 | `Over500_2026_P04_-_published.xlsx:1283` | 2026-07-15 | ANDY AND ES LIMITED | £56,941.82 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:589` | 2026-07-16 | BBOWT | £118,027.50 | Environment |
| 6 | `Over500_2026_P04_-_published.xlsx:623` | 2026-07-16 | BBOWT | £25,000.00 | Environment |
| 7 | `Over500_2026_P02_-_published.xlsx:738` | 2026-05-20 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 7 | `Over500_2026_P03_-_published.xlsx:2406` | 2026-06-18 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 8 | `Over500_2026_P03_-_published.xlsx:479` | 2026-06-29 | KPMG | £76,405.00 | Executive Director - Resources |
| 8 | `Over500_2026_P02_-_published.xlsx:655` | 2026-05-19 | KPMG | £34,250.00 | Finance, Property & Procurement |
| 9 | `Over500_2026_P03_-_published.xlsx:730` | 2026-06-23 | SCOTTISH & SOUTHERN | £101,258.24 | Environment |
| 9 | `Over500_2026_P04_-_published.xlsx:1282` | 2026-07-03 | SCOTTISH & SOUTHERN | £9,502.74 | Education & SEND |
| 10 | `Over500_2026_P02_-_published.xlsx:178` | 2026-05-27 | Continental Landscapes Ltd | £67,604.74 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:198` | 2026-05-27 | Continental Landscapes Ltd | £12,437.95 | Environment |

**C-03.2. Expected control.** A contract notice is published on the CDP for awards in the App B quotation band, and every CDP notice is approved and issued by the Service Lead for Procurement and Commissioning or their delegate. Details of every invitation to tender for goods and services contracts above the value CPR-08 sets are published. [CPR-73, CPR-75, CPR-14, CPR-08] Owner: Service Lead for Procurement and Commissioning or their delegate.

**T-03.2. Test.** For each supplier drawn in T-03.1 or T-03.3, and each unmatched high-value supplier brought into T-03.1 from an earlier test (T-09.1, T-02.1, T-01.1, T-01.2, T-06.1 or T-06.2), whose contract falls in the App B quotation band, obtain the CDP notice and its approval; compare the notice with the register entry. Pass if a CDP notice was published and approved and issued by the Service Lead for Procurement and Commissioning or their delegate, or the route used did not require one. For each goods or services contract, also obtain the published invitation-to-tender details; pass that element only if they were published or the route used needed no invitation to tender. [CPR-73, CPR-75, CPR-14, CPR-08, metric:$.tests.off_contract.suppliers_tested]  
**Evidence to inspect:** Published CDP notice, its approval record and the procurement route recorded for the contract.  
**Sample:** Examines the notices for the suppliers drawn in T-03.1 and T-03.3 and the unmatched high-value suppliers brought into T-03.1 from T-09.1, T-02.1, T-01.1, T-01.2, T-06.1 or T-06.2; no further payments are pulled.

**C-03.3. Expected control.** Before a Purchasing Scheme (such as a framework) is used, advice is sought confirming the council may use it, the purchases fall within its coverage and it complies with the Procurement Legislation and council requirements; the scheme's own procedures are then followed for the choice and conduct of the call-off; and a contract awarded under the scheme without further competition has the Monitoring Officer's prior written approval and, where applicable, the prior approval of the relevant board. [CPR-34, CPR-35, CPR-80] Owner: Monitoring Officer; relevant board where applicable (for a call-off without further competition).

**T-03.3. Test.** This is the separate agency-staff sample the auditor added at the gate, kept apart from the general procurement sample in T-03.1. For each sampled agency-staff supplier, obtain the council contract register entry, the contract or framework call-off record covering the sampled payments, the advice obtained before the Purchasing Scheme was used, and the award approval; compare the supplier, the service, the contract or call-off dates and the value with the payments. Pass if a valid contract recorded on the register, or a framework call-off made under a Purchasing Scheme for which the advice was obtained before use and whose procedures were followed (record whether a further competition was run; where it was not, the call-off passes only with the Monitoring Officer's prior written approval, and the relevant board's where applicable, dated before the call-off), or another permitted arrangement with the Monitoring Officer's prior written approval, covers the payments, and the award was approved at the App A band for its value. Do not conclude non-compliance until each of these routes has been checked: a missing notice is an indicator to check the council's contract register, not evidence. The sample takes the largest payments of each supplier; apply the same step, with no further payments pulled, to the supplier's other payments in the period. [CPR-34, CPR-35, CPR-41, CPR-78, CPR-80, metric:$.tests.high_value_suppliers.by_dominant_tag.agency_staff.suppliers, CPR-04, CPR-68, CPR-69]  
**Evidence to inspect:** Contract register entry, contract or framework call-off record, the advice confirming use of the Purchasing Scheme, the award approval, and purchase orders and invoices for the sampled payments.  
**Sample:** 1 item from `high-value-suppliers.csv`, where match_class = none, dominant_tag = agency_staff, largest annualised_estimate first, 3 payments per supplier, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, (only 1 available); 3 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:9` | 2026-06-15 | Comensura Ltd | £107,880.99 | Strategy & Governance |
| 1 | `Over500_2026_P02_-_published.xlsx:5` | 2026-05-12 | Comensura Ltd | £104,728.31 | Strategy & Governance |
| 1 | `Over500_2026_P04_-_published.xlsx:19` | 2026-07-31 | Comensura Ltd | £103,047.79 | Strategy & Governance |


## R-04: Spend continuing after every notice has expired [9 (High; Medium - High (Amber))]

**Audit objective.** To confirm that spend with general procurement suppliers whose matched notices had all ended before the period was covered by an approved extension, an approved variation or a recorded replacement award.

**C-04.1. Expected control.** An extension of an existing contract that provides for it is approved by the S151 Officer. [CPR-81] Owner: S151 Officer.

**T-04.1. Test.** For each sampled supplier, obtain the contract, its extension provision, any extension and the S151 Officer's approval; compare the extended term and the approval date with the payment dates. Pass if the contract provides for the extension and an S151-approved extension, dated before the extended term began, covers the payment dates. Apply the same step, with no further payments pulled, to every supplier in this population that an earlier test already drew (in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1 or T-03.3; the builder lists them as excluded in this sample line). [CPR-81, metric:$.tests.expired_notice_spend.suppliers]  
**Evidence to inspect:** Original contract, extension letter and the S151 Officer's approval.  
**Sample:** 6 items from `expired-notice-spend.csv`, where dominant_tag = general_procurement, largest annualised_estimate first, 2 payments per supplier, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-03.3, (only 6 available); 7 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:704` | 2026-06-16 | Hope & Clay (Construction) Ltd | £91,306.75 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:467` | 2026-05-08 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:531` | 2026-06-10 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 3 | `Over500_2026_P02_-_published.xlsx:459` | 2026-05-15 | CACI Limited | £12,071.67 | Children's Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:686` | 2026-06-22 | Morton Pattison Ltd | £1,102.00 | Environment |
| 5 | `Over500_2026_P03_-_published.xlsx:821` | 2026-06-03 | Davis and Associates Consultancy Limited | £800.00 | Chief Executive |
| 6 | `Over500_2026_P04_-_published.xlsx:58` | 2026-07-20 | Tactical Facilities Management Ltd | £681.94 | Development & Housing |

**C-04.2. Expected control.** Where continued supply rests on a variation rather than an extension, a contract below the Threshold has the prior written approval of the Monitoring Officer and S151 Officer; a replacement award is notified and recorded on the Council Contract Register. [CPR-82, CPR-41] Owner: Monitoring Officer and S151 Officer; relevant Service Director for the register notification.

**T-04.2. Test.** For each supplier drawn in T-04.1, or brought into T-04.1 from earlier tests, that has no approved extension, obtain any variation and its approvals and the contract register entry for any replacement award; compare their dates with the payment dates. Pass if a variation with the prior written approval of the Monitoring Officer and S151 Officer (or, above the Threshold, the board route; both are recorded while the Threshold is null), or a replacement award recorded on the register, covers the payment dates. [CPR-82, CPR-41]  
**Evidence to inspect:** Variation records and approvals; contract register entry and award record for any replacement contract.  
**Sample:** Examines variations and the register for the suppliers drawn in T-04.1 and those brought in from earlier tests; no further payments are pulled.


## R-05: Spend running above the awarded contract value [12 (High; Medium - High (Amber))]

**Audit objective.** To confirm that spend running above the awarded contract value was covered by a variation approved in advance at the route the Rules require, and that award values on the register are current.

**C-05.1. Expected control.** A variation of the scope of a contract with a value below the Threshold has the prior written approval of the Monitoring Officer and S151 Officer. [CPR-82] Owner: Monitoring Officer and S151 Officer.

**T-05.1. Test.** For each sampled supplier, obtain the contract, its awarded value and any variation; reconcile the supplier's spend to the contract (other contracts with the same supplier are excluded first) and compare the variation dates with the date spend passed the award. Pass if a variation with prior written Monitoring Officer and S151 Officer approval covers the spend above the award, or the spend is shown to belong to other contracts, or the register's award value is shown to be out of date and is corrected. Apply the same step, with no further payments pulled, to every flagged supplier an earlier test already drew (in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-03.3 or T-04.1; the builder lists them as excluded in this sample line). The source file carries no tag column, so this sample is not filtered to general procurement. [CPR-82, metric:$.tests.spend_vs_award.flagged]  
**Evidence to inspect:** Contract, award value, variation records and their approvals; the contract register entry.  
**Sample:** 7 items from `spend-vs-award.csv`, where flag = True, largest ratio first, 2 payments per supplier, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-03.3, T-04.1, (only 7 available); 12 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:905` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £129,125.00 | Finance, Property & Procurement |
| 1 | `Over500_2026_P04_-_published.xlsx:492` | 2026-07-22 | NEC SOFTWARE SOLUTIONS UK LIMITED | £91,629.15 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:384` | 2026-06-04 | Exacom Systems Ltd | £12,105.85 | Development & Housing |
| 3 | `Over500_2026_P04_-_published.xlsx:207` | 2026-07-22 | ACE WHEELCHAIR TRAVEL | £4,840.00 | Education & SEND |
| 3 | `Over500_2026_P04_-_published.xlsx:328` | 2026-07-29 | ACE WHEELCHAIR TRAVEL | £3,916.00 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:1276` | 2026-07-22 | WCL UK Ltd (Trading as Everything ICT) | £102,882.78 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:276` | 2026-06-30 | SMS-Environmental Ltd | £2,070.00 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:365` | 2026-07-09 | SMS-Environmental Ltd | £1,335.60 | Adult Social Care |
| 6 | `Over500_2026_P02_-_published.xlsx:460` | 2026-05-20 | Softcat Ltd | £8,979.02 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:375` | 2026-06-17 | Softcat Ltd | £2,025.98 | Transformation, Customer & ICT |
| 7 | `Over500_2026_P03_-_published.xlsx:371` | 2026-06-08 | IDOX SOFTWARE LTD | £48,579.20 | Community Services |
| 7 | `Over500_2026_P02_-_published.xlsx:462` | 2026-05-20 | IDOX SOFTWARE LTD | £2,647.21 | Development & Housing |

**C-05.2. Expected control.** A variation of the scope of a contract with a value above the Threshold is approved by the relevant board after an extension report with a recommendation from the Monitoring Officer and S151 Officer. [CPR-83] Owner: relevant board, on recommendation from the Monitoring Officer and S151 Officer.

**T-05.2. Test.** For each supplier drawn in T-05.1, or brought into T-05.1 from earlier tests, whose contract may exceed the Threshold, obtain the extension report and the board minute approving the variation; compare the approval date with the date spend passed the award. Because the Threshold is not supplied, record both possible routes. Pass if the board approved the variation, on an extension report recommended by the Monitoring Officer and S151 Officer, before the spend exceeded the award. [CPR-83]  
**Evidence to inspect:** Extension report, board minutes and the Monitoring Officer and S151 Officer recommendation.  
**Sample:** Examines board approvals for the suppliers drawn in T-05.1 and the flagged suppliers brought in from earlier tests; no further payments are pulled.


## R-07: Care and education placements: record of the choice of provider [9 (High; Medium - High (Amber))]

**Audit objective.** To confirm that care and education placements paid during the period carried the case-note record of the reasons for the choice of provider, and that placement contracts were valued as a whole and approved by the relevant board where their value requires it.

**C-07.1. Expected control.** Service Directors ensure that a record of the reasons for the choice of provider is maintained on the individual's case notes for every placement made under the App C row F exemption. [CPR-84] Owner: Service Directors.

**T-07.1. Test.** First, from the placement agreement and the service record, confirm that the sampled payment is for one of the social care services listed a) to f) in App C row F; where it is not, compare the requirement's aggregated value with App B rows A, B1 or B2, and C, and pass it only on the route for that value: at least one quote (row A); at least three appropriate sources invited via the Procurement Portal and a contract notice published on the CDP (rows B1 or B2); at least five written tenders sought via the Portal (row C, for works, concession and light touch requirements); or an approved exclusion with the Monitoring Officer's prior written approval. For each sampled payment, identify the placement it pays for and obtain the individual's case notes under the council's data protection arrangements (record no personal details in working papers); compare the case-note entry with the placement start date and provider. Pass if the case notes hold a record of the reasons for choosing that provider, made no later than the placement start. [CPR-84, metric:$.tests.split_purchases.care_or_education_placement.windows, history:AUD-18, CPR-71, CPR-72, CPR-74, CPR-78, CPR-73, CPR-75, CPR-76]  
**Evidence to inspect:** Case-note entry recording the reasons for the choice of provider, the placement agreement and the invoice for each sampled payment.  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = care_or_education_placement, largest window_total first, largest 2 payments per item, one item per supplier_norm, excluding suppliers and rows already drawn in T-09.1, T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-03.3, T-04.1, T-05.1; 20 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P04_-_published.xlsx:1850` | 2026-07-08 | BUPA Care Services | £10,400.00 | Adult Social Care |
| 1 | `Over500_2026_P04_-_published.xlsx:1039` | 2026-07-08 | BUPA Care Services | £9,903.62 | Adult Social Care |
| 2 | `Over500_2026_P04_-_published.xlsx:2239` | 2026-07-01 | Affinity Trust Support Ltd | £24,926.00 | Adult Social Care |
| 2 | `Over500_2026_P03_-_published.xlsx:1629` | 2026-06-24 | Affinity Trust Support Ltd | £17,444.96 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:1642` | 2026-05-13 | VOYAGE CARE | £14,756.16 | Adult Social Care |
| 3 | `Over500_2026_P03_-_published.xlsx:1465` | 2026-06-10 | VOYAGE CARE | £14,756.16 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:1358` | 2026-06-10 | We Are The Care Company Ltd | £7,618.32 | Adult Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:838` | 2026-06-10 | We Are The Care Company Ltd | £5,175.36 | Adult Social Care |
| 5 | `Over500_2026_P02_-_published.xlsx:1454` | 2026-05-01 | GCH (Alder) Ltd t/a Hungerford Care Home | £18,144.00 | Adult Social Care |
| 5 | `Over500_2026_P02_-_published.xlsx:1508` | 2026-05-20 | GCH (Alder) Ltd t/a Hungerford Care Home | £18,144.00 | Adult Social Care |
| 6 | `Over500_2026_P04_-_published.xlsx:2506` | 2026-07-22 | DIMENSIONS (NSO) LTD | £12,436.96 | Adult Social Care |
| 6 | `Over500_2026_P04_-_published.xlsx:3023` | 2026-07-15 | DIMENSIONS (NSO) LTD | £9,452.49 | Adult Social Care |
| 7 | `Over500_2026_P03_-_published.xlsx:2945` | 2026-06-24 | Transparent Care Ltd | £14,388.60 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:2307` | 2026-07-08 | Transparent Care Ltd | £14,388.60 | Adult Social Care |
| 8 | `Over500_2026_P04_-_published.xlsx:2229` | 2026-07-01 | Brighter Living Care Ltd | £19,317.76 | Adult Social Care |
| 8 | `Over500_2026_P04_-_published.xlsx:2968` | 2026-07-01 | Brighter Living Care Ltd | £19,317.76 | Adult Social Care |
| 9 | `Over500_2026_P02_-_published.xlsx:1430` | 2026-05-13 | CARE UK Community Partnerships Ltd | £8,529.07 | Adult Social Care |
| 9 | `Over500_2026_P03_-_published.xlsx:2827` | 2026-06-10 | CARE UK Community Partnerships Ltd | £7,745.92 | Adult Social Care |
| 10 | `Over500_2026_P03_-_published.xlsx:1625` | 2026-06-17 | SM Voice Advocacy Limited | £15,847.26 | Adult Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:3012` | 2026-07-08 | SM Voice Advocacy Limited | £15,364.44 | Adult Social Care |

**C-07.2. Expected control.** Where the exemption is applied, a placement contract is valued as a whole, not split, and a contract with an annual or total value above the Threshold is approved by the relevant board. [CPR-85, CPR-15] Owner: relevant board.

**T-07.2. Test.** For each window drawn in T-07.1, establish whether its payments relate to one individual's placement or to several, and obtain the contract or placement agreements and their assessed annual or total value; compare that value with the Threshold (both possible routes are recorded while the Threshold is null). Pass if the payments are separate placements each with its own record, or the placement was valued as a whole and, where that value may exceed the Threshold, the relevant board approved it. [CPR-85, CPR-15, metric:$.tests.split_purchases.care_or_education_placement.windows]  
**Evidence to inspect:** Placement agreements and their assessed values, any framework or block contract with the provider, and the board approval where one is required.  
**Sample:** Examines the valuation and board approval of the placement windows already drawn in T-07.1; no further payments are pulled.


## Prepared-by-client (PBC) request list

Derived from the test steps above. Each item names the tests that need it.

| # | Risk | Item requested | For tests |
|---|---|---|---|
| 1 | R-09 | contract and total contract value for each sampled window | T-09.1 |
| 2 | R-09 | Key Decision record and Forward Plan entry | T-09.1 |
| 3 | R-09 | board report and minute approving the award | T-09.1 |
| 4 | R-09 | purchase orders and invoices for the sampled payments | T-09.1 |
| 5 | R-09 | Executive Director, S151 officer and Monitoring Officer recommendation and Call-In record | T-09.1 |
| 6 | R-09 | Executive minute approving the award | T-09.2 |
| 7 | R-09 | quarterly Executive report listing contracts being procured | T-09.2 |
| 8 | R-09 | delegated-decision record for each sampled contract | T-09.3 |
| 9 | R-09 | Scheme of Delegation in force during the period | T-09.3 |
| 10 | R-09 | board-approved written report, where App A row 2 applies | T-09.3 |
| 11 | R-02 | purchase orders and invoices for the sampled payments | T-02.1 |
| 12 | R-02 | requisition records for the sampled payments | T-02.1 |
| 13 | R-02 | contract register entry for each sampled supplier | T-02.1 |
| 14 | R-02 | Procurement Portal invitation log for the sampled windows | T-02.2 |
| 15 | R-02 | quotes or tender record for the sampled windows | T-02.2 |
| 16 | R-02 | contract notice for the sampled windows | T-02.2 |
| 17 | R-02 | waiver or exception report, its documentation and its approvals, where one is relied on | T-02.2 |
| 18 | R-02 | delegated-decision record for each sampled window | T-02.3 |
| 19 | R-02 | board report approving the award, where App A requires one | T-02.3 |
| 20 | R-01 | purchase orders and invoices for the sampled payments | T-01.1, T-01.2 |
| 21 | R-01 | Procurement Portal invitation log for the related requirement | T-01.1 |
| 22 | R-01 | quotes or tender record for the related requirement | T-01.1 |
| 23 | R-01 | contract notice for the related requirement | T-01.1 |
| 24 | R-01 | waiver or exception report, its documentation and its approvals, where one is relied on | T-01.1 |
| 25 | R-01 | quote obtained for the related requirement | T-01.2 |
| 26 | R-01 | evaluation criteria issued with the invitation | T-01.3 |
| 27 | R-01 | evaluation record | T-01.3 |
| 28 | R-01 | award decision record | T-01.3 |
| 29 | R-06 | purchase orders and invoices for the sampled payments | T-06.1, T-06.2 |
| 30 | R-06 | credit notes or refund records for any recovered duplicate | T-06.1, T-06.2 |
| 31 | R-06 | accounts payable duplicate-check report for the period | T-06.1 |
| 32 | R-03 | contract register entry for each sampled supplier | T-03.1 |
| 33 | R-03 | award notification to the Service Lead for Commissioning and Procurement | T-03.1 |
| 34 | R-03 | Purchasing Scheme call-off or exemption record and its approval, where one is relied on | T-03.1 |
| 35 | R-03 | purchase orders and invoices for the sampled payments | T-03.1, T-03.3 |
| 36 | R-03 | contract notice for each sampled supplier's contract | T-03.2 |
| 37 | R-03 | notice approval by the Service Lead for Procurement and Commissioning | T-03.2 |
| 38 | R-03 | published invitation-to-tender details for each sampled goods or services contract | T-03.2 |
| 39 | R-03 | contract register entry for each sampled agency-staff supplier | T-03.3 |
| 40 | R-03 | contract or framework call-off record for the sampled payments | T-03.3 |
| 41 | R-03 | advice confirming the council may use the Purchasing Scheme | T-03.3 |
| 42 | R-03 | award approval at the App A band for the contract value | T-03.3 |
| 43 | R-03 | Monitoring Officer prior written approval of any call-off made without further competition | T-03.3 |
| 44 | R-04 | contract and any extension for each sampled supplier | T-04.1 |
| 45 | R-04 | S151 Officer approval of the extension | T-04.1 |
| 46 | R-04 | purchase orders and invoices for the sampled payments | T-04.1 |
| 47 | R-04 | variation record and its approvals, where one is relied on | T-04.2 |
| 48 | R-04 | contract register entry for any replacement award | T-04.2 |
| 49 | R-04 | award decision record for the replacement contract | T-04.2 |
| 50 | R-05 | contract and variation records for each sampled supplier | T-05.1 |
| 51 | R-05 | Monitoring Officer and S151 Officer approval of the variation | T-05.1 |
| 52 | R-05 | purchase orders and invoices for the sampled payments | T-05.1 |
| 53 | R-05 | extension report and board minutes approving the variation | T-05.2 |
| 54 | R-07 | case-note record of the choice of provider for each sampled placement | T-07.1 |
| 55 | R-07 | placement agreement for each sampled placement | T-07.1 |
| 56 | R-07 | purchase orders and invoices for the sampled payments | T-07.1 |
| 57 | R-07 | quotes or tender record, Portal invitation log, CDP notice or exclusion approval for any sampled payment that is not a row F service | T-07.1 |
| 58 | R-07 | placement agreements and their assessed values for the sampled windows | T-07.2 |
| 59 | R-07 | board approval of the placement contract, where its value requires one | T-07.2 |
