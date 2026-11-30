# Audit program

*Generated 2026-11-29T00:00:00Z by `build_pack.py` from `audit-plan.json`, `risk-register.md` (revision 1), `auditor-comments.md` by Anurag Lahon dated 2026-11-29, `rules.json` and `analytics.json`. Status: DRAFT for challenge, QA review and auditor sign-off.*

**Indicators, not findings.** Every test below checks a control against a pattern in public data. Nothing here asserts wrongdoing by the council, a department, an officer or a supplier.

7 risks in scope, 16 controls, 17 tests, 137 sampled transactions. Samples are drawn by the builder from `analytics-full/` by the recipe stated under each test, and every transaction is listed with its workbook row.


## R-02: Possible split purchases below competition thresholds [16 (Extreme; Extreme)]

**Audit objective.** To confirm that requirements were aggregated and procured as a whole, through the competition and approval route for their total value, for general procurement payments during the period.

**C-02.1. Expected control.** Requirements are not split or disaggregated to avoid the Procurement Legislation or the Rules; related purchases from one supplier are procured as one requirement. [CPR-11]

**T-02.1. Test.** For each sampled window (one window per supplier, largest window total first), obtain the purchase orders, invoices and narratives for every payment in the window's row_ids, vouching the drawn transactions in detail; compare the goods or services, the requisitioning officer and the dates to decide whether the payments form one requirement. Pass if the payments relate to genuinely separate requirements, or if they were procured as one requirement under a single quote, tender or call-off. [CPR-11, metric:$.tests.split_purchases.general_procurement.windows]  
**Evidence to inspect:** Purchase orders, invoices and requisitions for every payment in each sampled window's row_ids (the drawn transactions are the vouched items); the contract or call-off record for the supplier.  
**Sample:** 10 items from `split-purchases-windows.csv`, where dominant_tag = general_procurement, largest window_total first, largest 3 payments per item, one item per supplier_norm; 30 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:709` | 2026-05-05 | VolkerHighways Ltd | £311,353.42 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:711` | 2026-05-26 | VolkerHighways Ltd | £200,305.25 | Environment |
| 1 | `Over500_2026_P02_-_published.xlsx:702` | 2026-05-13 | VolkerHighways Ltd | £195,844.36 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:823` | 2026-05-13 | RUSKIN MILL TRUST | £179,236.76 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:1822` | 2026-05-13 | RUSKIN MILL TRUST | £151,859.86 | Adult Social Care |
| 2 | `Over500_2026_P03_-_published.xlsx:802` | 2026-06-02 | RUSKIN MILL TRUST | £122,817.82 | Adult Social Care |
| 3 | `Over500_2026_P02_-_published.xlsx:473` | 2026-05-27 | SoftwareONE UK Ltd | £375,697.68 | Transformation, Customer & ICT |
| 3 | `Over500_2026_P02_-_published.xlsx:474` | 2026-05-27 | SoftwareONE UK Ltd | £85,871.04 | Transformation, Customer & ICT |
| 3 | `Over500_2026_P02_-_published.xlsx:653` | 2026-05-27 | SoftwareONE UK Ltd | £59,650.56 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P04_-_published.xlsx:1415` | 2026-07-15 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 4 | `Over500_2026_P04_-_published.xlsx:680` | 2026-07-29 | WEST BERKSHIRE MENCAP | £18,035.64 | Adult Social Care |
| 4 | `Over500_2026_P04_-_published.xlsx:869` | 2026-07-15 | WEST BERKSHIRE MENCAP | £12,370.88 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:649` | 2026-07-08 | PURLEY PARK TRUST LTD | £10,156.00 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:847` | 2026-07-08 | PURLEY PARK TRUST LTD | £9,702.44 | Adult Social Care |
| 5 | `Over500_2026_P04_-_published.xlsx:806` | 2026-07-08 | PURLEY PARK TRUST LTD | £9,665.00 | Adult Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:13` | 2026-06-01 | The Better Group Ltd | £24,088.98 | Children's Social Care |
| 6 | `Over500_2026_P03_-_published.xlsx:2397` | 2026-06-01 | The Better Group Ltd | £22,361.26 | Adult Social Care |
| 6 | `Over500_2026_P02_-_published.xlsx:9` | 2026-05-28 | The Better Group Ltd | £20,457.43 | Adult Social Care |
| 7 | `Over500_2026_P04_-_published.xlsx:450` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,615.23 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:452` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £9,483.38 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:183` | 2026-07-08 | WEAVAWAY TRAVEL LTD | £8,226.54 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:284` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £3,120.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:424` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,940.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:427` | 2026-05-28 | FD TRAVELS LIMITED T/A SCHOOL EXPRESS | £2,925.00 | Education & SEND |
| 9 | `Over500_2026_P04_-_published.xlsx:735` | 2026-07-13 | Roadside Technologies Ltd | £21,000.00 | Environment |
| 9 | `Over500_2026_P04_-_published.xlsx:733` | 2026-07-13 | Roadside Technologies Ltd | £11,188.22 | Environment |
| 9 | `Over500_2026_P04_-_published.xlsx:1287` | 2026-07-13 | Roadside Technologies Ltd | £10,298.22 | Environment |
| 10 | `Over500_2026_P03_-_published.xlsx:269` | 2026-06-12 | Newbury & District Ltd | £14,852.00 | Environment |
| 10 | `Over500_2026_P03_-_published.xlsx:268` | 2026-06-01 | Newbury & District Ltd | £13,826.61 | Environment |
| 10 | `Over500_2026_P02_-_published.xlsx:440` | 2026-05-19 | Newbury & District Ltd | £12,907.01 | Environment |

**C-02.2. Expected control.** Where the aggregate value of a requirement reaches the quotation band in App B, invitations to quote are sent via the Procurement Portal to at least three appropriate sources. [CPR-67, CPR-69]

**T-02.2. Test.** For each window drawn in T-02.1 that T-02.1 judged to be one requirement, obtain the quotation record; compare the number of sources invited through the Portal with the App B route for the window's aggregate value. Pass if at least three appropriate sources were invited via the Portal, or a valid waiver covers the purchase. A waiver counts only if it was sought in advance and granted by the Monitoring Officer and/or the chief finance officer as CPR-21 requires, approved at the route for the value band (both possible routes are recorded while the Threshold is null), and backed by a written exception report to the relevant board in advance. [CPR-67, CPR-69, CPR-21, CPR-22, CPR-23, CPR-24, CPR-27, metric:$.tests.split_purchases.t_25000.general_procurement_windows]  
**Evidence to inspect:** Procurement Portal invitation log, quotes received and the evaluation record for each window judged to be one requirement.  
**Sample:** Examines the procurement record of the windows already drawn in T-02.1; no further payments are pulled.

**C-02.3. Expected control.** The award of the aggregate requirement is approved by the approver App A sets for its total value before the contract is awarded. [CPR-05, CPR-62, CPR-63] Owner: approver set out in Appendix A.

**T-02.3. Test.** For each window drawn in T-02.1 that T-02.1 judged to be one requirement, identify the App A band of its aggregate value and obtain the award approval; compare the approver and date with App A. Pass if the approver App A names for that band approved the award before it was made. [CPR-05, CPR-62, CPR-63, metric:$.tests.split_purchases.t_500000.general_procurement_windows]  
**Evidence to inspect:** Delegated-decision record, board report or Key Decision record for each window judged to be one requirement.  
**Sample:** Examines the award approval of the windows already drawn in T-02.1; no further payments are pulled.


## R-01: Payments clustering just below quotation and tender thresholds [12 (High; Medium - High)]

**Audit objective.** To confirm that the quotation and tender procedures the Rules require operated for general procurement payments falling just below the quotation and tender thresholds during the period.

**C-01.1. Expected control.** Requirements valued in the App B quotation band are put to at least three appropriate sources via the Procurement Portal (goods and services, or works, concession and light touch), with a contract notice published on the CDP. [CPR-67, CPR-69, CPR-68, CPR-70]

**T-01.1. Test.** For each sampled payment just below the quotation band, obtain the purchase order and the requirement's total value; compare the total with the App B bands. Pass if the requirement's total is genuinely below the band, or if the Portal log shows at least three appropriate sources invited (App B row B1 for goods and services, row B2 for works) and a CDP notice was published, or a valid waiver covers the purchase. A waiver counts only if it was sought in advance and granted by the Monitoring Officer and/or the chief finance officer as CPR-21 requires, approved at the route for the value band (both possible routes are recorded while the Threshold is null), and backed by a written exception report to the relevant board in advance. [CPR-67, CPR-69, CPR-68, CPR-70, CPR-21, CPR-22, CPR-23, CPR-24, CPR-27, metric:$.tests.threshold_clustering.t_25000.tag_split.general_procurement]  
**Evidence to inspect:** Purchase order, quote record, Procurement Portal invitation log and CDP notice for the requirement behind each sampled payment; any waiver and its approvals.  
**Sample:** 6 items from `threshold-clustering.csv`, where threshold = 25000.0, tag = general_procurement, largest Net amount first, excluding suppliers and rows already drawn in T-02.1, (only 6 available); 6 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:649` | 2026-06-18 | Triple Value Impact | £24,244.00 | Chief Executive |
| 2 | `Over500_2026_P02_-_published.xlsx:560` | 2026-05-12 | DevComms South East Ltd | £24,227.07 | Development & Housing |
| 3 | `Over500_2026_P03_-_published.xlsx:396` | 2026-06-10 | BookingLab Limited | £24,000.00 | Transformation, Customer & ICT |
| 4 | `Over500_2026_P02_-_published.xlsx:530` | 2026-05-27 | Elior UK PLC | £23,694.03 | Adult Social Care |
| 5 | `Over500_2026_P03_-_published.xlsx:440` | 2026-06-16 | Elior UK PLC | £23,516.69 | Adult Social Care |
| 6 | `Over500_2026_P04_-_published.xlsx:533` | 2026-07-28 | Elior UK PLC | £23,173.08 | Adult Social Care |

**C-01.2. Expected control.** Requirements whose total value is in App B row A are supported by at least one quote from an appropriate source. [CPR-66]

**T-01.2. Test.** For each sampled payment just below the lowest quotation threshold, obtain the purchase order and any related orders for the same requirement; compare the requirement's total value with App B row A. Pass if the total is below row A, or if at least one quote from an appropriate source is on file. [CPR-66, metric:$.tests.threshold_clustering.t_1000.tag_split.general_procurement]  
**Evidence to inspect:** Purchase orders, related orders for the same requirement, and the quote on file.  
**Sample:** 10 items from `threshold-clustering.csv`, where threshold = 1000.0, tag = general_procurement, largest Net amount first, excluding suppliers and rows already drawn in T-02.1, T-01.1; 10 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:34` | 2026-05-08 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:449` | 2026-05-27 | PREPAID FINANCIAL SERVICES | £1,000.00 | Development & Housing |
| 3 | `Over500_2026_P02_-_published.xlsx:538` | 2026-05-13 | Becky Turner | £1,000.00 | Adult Social Care |
| 4 | `Over500_2026_P02_-_published.xlsx:662` | 2026-05-06 | H F Limited | £1,000.00 | Finance, Property & Procurement |
| 5 | `Over500_2026_P03_-_published.xlsx:50` | 2026-06-03 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 6 | `Over500_2026_P03_-_published.xlsx:280` | 2026-06-25 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 7 | `Over500_2026_P03_-_published.xlsx:651` | 2026-06-15 | MOTOFIX ACCIDENT REPAIR CENTRE LTD | £1,000.00 | Finance, Property & Procurement |
| 8 | `Over500_2026_P04_-_published.xlsx:50` | 2026-07-09 | BERKSHIRE MECHANICAL SERVICES | £1,000.00 | Development & Housing |
| 9 | `Over500_2026_P04_-_published.xlsx:535` | 2026-07-16 | BCJD Ltd | £1,000.00 | Adult Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:613` | 2026-07-16 | ALAN FULLER | £1,000.00 | Community Services |

**C-01.3. Expected control.** Quotes and tenders are evaluated against criteria notified in advance, the award goes to the most advantageous offer, and the evaluation and award documentation is kept. [CPR-16, CPR-18, CPR-34] Owner: relevant Service Director.

**T-01.3. Test.** For each requirement drawn in T-01.1 or T-01.2 for which quotes or tenders were sought, obtain the retained procurement documentation; compare the criteria applied with those notified to bidders and the award with the evaluation outcome. Pass if the documentation is kept, the criteria were notified in advance and the award went to the most advantageous offer as evaluated. [CPR-16, CPR-18, CPR-34]  
**Evidence to inspect:** Invitation documents stating the criteria, evaluation scoring and the award record.  
**Sample:** Examines the evaluation and award records of the requirements already drawn in T-01.1 and T-01.2; no further payments are pulled.


## R-06: Candidate duplicate payments [12 (High; Medium - High)]

**Audit objective.** To confirm that each general procurement payment in the period was made against one valid, undisputed invoice, and that candidate duplicate payments are detected and recovered.

**C-06.1. Expected control.** Accounts payable prevents and detects duplicate payments, pays each valid, undisputed invoice once, and recovers any duplicate found. The Rules name no owner for this accounts payable control; they bear only on the valid, undisputed invoice element. [CPR-42, history:AUD-15, metric:$.tests.duplicates.same_timestamp.general_procurement_groups]

**T-06.1. Test.** For each sampled same-time candidate group, obtain the invoice behind every payment; compare invoice numbers, dates, amounts and the goods or services. Pass if each payment matches a separate valid invoice, or the duplicate was detected and recovered (credit note or refund on file). [CPR-42, metric:$.tests.duplicates.same_timestamp.general_procurement_groups, history:AUD-15]  
**Evidence to inspect:** Invoices, remittances and any credit notes or refunds for the sampled payments; the accounts payable duplicate-check report.  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = same_timestamp, tag = general_procurement, largest amount first, largest 3 payments per item, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2; 21 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:2134` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 1 | `Over500_2026_P03_-_published.xlsx:2141` | 2026-06-18 | SEISMIC SEWAGE SYSTEMS LTD | £5,360.00 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:833` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:834` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:836` | 2026-05-01 | RESPONSE ORGANISATION | £2,568.96 | Adult Social Care |
| 3 | `Over500_2026_P04_-_published.xlsx:162` | 2026-07-21 | COMPASS EXECUTIVE CARS (UK) LTD | £2,178.00 | Education & SEND |
| 3 | `Over500_2026_P04_-_published.xlsx:171` | 2026-07-21 | COMPASS EXECUTIVE CARS (UK) LTD | £2,178.00 | Education & SEND |
| 4 | `Over500_2026_P03_-_published.xlsx:165` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 4 | `Over500_2026_P03_-_published.xlsx:334` | 2026-06-30 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £2,050.00 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:716` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:2413` | 2026-06-25 | AMR CONSULT LTD | £2,046.67 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:324` | 2026-06-02 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:332` | 2026-06-02 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:163` | 2026-07-22 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:240` | 2026-07-22 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,500.00 | Education & SEND |
| 8 | `Over500_2026_P03_-_published.xlsx:195` | 2026-06-22 | COMPASS EXECUTIVE CARS (UK) LTD | £1,485.00 | Education & SEND |
| 8 | `Over500_2026_P03_-_published.xlsx:331` | 2026-06-22 | COMPASS EXECUTIVE CARS (UK) LTD | £1,485.00 | Education & SEND |
| 9 | `Over500_2026_P03_-_published.xlsx:645` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |
| 9 | `Over500_2026_P03_-_published.xlsx:646` | 2026-06-09 | BPR Ltd trading as We Are Lean and Agile | £1,400.00 | Transformation, Customer & ICT |
| 10 | `Over500_2026_P02_-_published.xlsx:237` | 2026-05-08 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,400.00 | Education & SEND |
| 10 | `Over500_2026_P02_-_published.xlsx:286` | 2026-05-08 | DANIEL GRIFFITHS T/A BLUEBIRD PASSENGER SERVICES | £1,400.00 | Education & SEND |

**T-06.2. Test.** For each sampled different-time candidate group, obtain the invoice behind every payment; compare invoice numbers, dates, amounts and service periods. Pass if each payment matches a separate valid invoice for a distinct delivery or period, or the duplicate was detected and recovered. [CPR-42, metric:$.tests.duplicates.different_time.general_procurement_groups]  
**Evidence to inspect:** Invoices, remittances and any credit notes or refunds for the sampled payments.  
**Sample:** 10 items from `duplicates-groups.csv`, where tier = different_time, tag = general_procurement, largest amount first, largest 3 payments per item, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2, T-06.1; 23 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:2160` | 2026-05-12 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 1 | `Over500_2026_P02_-_published.xlsx:2161` | 2026-05-13 | TWO SAINTS LTD | £27,147.69 | Development & Housing |
| 2 | `Over500_2026_P02_-_published.xlsx:8` | 2026-05-13 | Pavillion Publishing and Media Ltd | £9,084.60 | Adult Social Care |
| 2 | `Over500_2026_P02_-_published.xlsx:643` | 2026-05-14 | Pavillion Publishing and Media Ltd | £9,084.60 | Executive Director People - Children's Services |
| 3 | `Over500_2026_P04_-_published.xlsx:259` | 2026-07-13 | BROADWAY CARS | £5,330.00 | Education & SEND |
| 3 | `Over500_2026_P04_-_published.xlsx:264` | 2026-07-13 | BROADWAY CARS | £5,330.00 | Education & SEND |
| 3 | `Over500_2026_P04_-_published.xlsx:474` | 2026-07-13 | BROADWAY CARS | £5,330.00 | Education & SEND |
| 4 | `Over500_2026_P03_-_published.xlsx:459` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 4 | `Over500_2026_P03_-_published.xlsx:467` | 2026-06-25 | LOCAL GOVERNMENT PROPERTY CONSULTANTS (LGPC) | £4,925.00 | Finance, Property & Procurement |
| 5 | `Over500_2026_P03_-_published.xlsx:427` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 5 | `Over500_2026_P03_-_published.xlsx:431` | 2026-06-17 | BRITISH TELECOM | £4,364.06 | Transformation, Customer & ICT |
| 6 | `Over500_2026_P02_-_published.xlsx:412` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 6 | `Over500_2026_P02_-_published.xlsx:416` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 6 | `Over500_2026_P02_-_published.xlsx:418` | 2026-05-27 | BROADWAY CARS | £3,900.00 | Education & SEND |
| 7 | `Over500_2026_P02_-_published.xlsx:369` | 2026-05-12 | BROADWAY CARS | £3,640.00 | Education & SEND |
| 7 | `Over500_2026_P02_-_published.xlsx:372` | 2026-05-12 | BROADWAY CARS | £3,640.00 | Education & SEND |
| 7 | `Over500_2026_P02_-_published.xlsx:395` | 2026-05-13 | BROADWAY CARS | £3,640.00 | Education & SEND |
| 8 | `Over500_2026_P02_-_published.xlsx:202` | 2026-05-06 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 8 | `Over500_2026_P02_-_published.xlsx:203` | 2026-05-13 | CRESCENT SIGNS LTD | £2,300.00 | Environment |
| 9 | `Over500_2026_P02_-_published.xlsx:233` | 2026-05-05 | Valley Cars | £2,004.00 | Education & SEND |
| 9 | `Over500_2026_P02_-_published.xlsx:234` | 2026-05-06 | Valley Cars | £2,004.00 | Education & SEND |
| 10 | `Over500_2026_P04_-_published.xlsx:128` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |
| 10 | `Over500_2026_P04_-_published.xlsx:129` | 2026-07-28 | Glen Cleaning Company Ltd | £1,533.99 | Children's Social Care |


## R-03: High-value suppliers with no matching contract notice found [9 (High; Medium - High)]

**Audit objective.** To confirm that the contracts behind spend with high-value general procurement suppliers were recorded on the council's contract register and advertised as the Rules require during the period.

**C-03.1. Expected control.** Every contract award is notified to the Service Lead for Commissioning and Procurement and recorded on the Council Contract Register. [CPR-37]

**T-03.1. Test.** For each sampled supplier, obtain the council's contract register entry covering the sampled payments; compare the supplier, the service and the contract dates with the payments. Pass if a register entry covers the payments, or a recorded framework call-off (with the Monitoring Officer's prior written approval where App C row C requires it) or exemption explains the absence of a council notice. Apply the same step, with no further payments pulled, to the suppliers drawn in T-02.1 that have no matching notice in the analytics, so the largest unmatched suppliers excluded from this sample still have their register entry tested. [CPR-37, CPR-75, metric:$.tests.off_contract.no_notice_found_general_procurement]  
**Evidence to inspect:** Council contract register entries, framework call-off records and the award record for each sampled supplier.  
**Sample:** 10 items from `high-value-suppliers.csv`, where match_class = none, dominant_tag = general_procurement, largest annualised_estimate first, 2 payments per supplier, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2, T-06.1, T-06.2; 19 transactions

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
| 5 | `Over500_2026_P03_-_published.xlsx:183` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £73,296.50 | Education & SEND |
| 5 | `Over500_2026_P03_-_published.xlsx:203` | 2026-06-03 | Sikandar Hayat t/a Prompt Cars | £26,085.00 | Education & SEND |
| 6 | `Over500_2026_P03_-_published.xlsx:661` | 2026-06-08 | ANDY AND ES LIMITED | £59,335.72 | Education & SEND |
| 6 | `Over500_2026_P04_-_published.xlsx:1283` | 2026-07-15 | ANDY AND ES LIMITED | £56,941.82 | Education & SEND |
| 7 | `Over500_2026_P04_-_published.xlsx:589` | 2026-07-16 | BBOWT | £118,027.50 | Environment |
| 7 | `Over500_2026_P04_-_published.xlsx:623` | 2026-07-16 | BBOWT | £25,000.00 | Environment |
| 8 | `Over500_2026_P03_-_published.xlsx:2217` | 2026-06-10 | BRACKNELL FOREST BOROUGH CNCL | £130,310.57 | Finance, Property & Procurement |
| 9 | `Over500_2026_P02_-_published.xlsx:738` | 2026-05-20 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 9 | `Over500_2026_P03_-_published.xlsx:2406` | 2026-06-18 | ANCHOR PIPEWORK LIMITED | £33,148.00 | Finance, Property & Procurement |
| 10 | `Over500_2026_P03_-_published.xlsx:479` | 2026-06-29 | KPMG | £76,405.00 | Executive Director - Resources |
| 10 | `Over500_2026_P02_-_published.xlsx:655` | 2026-05-19 | KPMG | £34,250.00 | Finance, Property & Procurement |

**C-03.2. Expected control.** A contract notice is published on the CDP for awards in the bands that require one, approved and issued by the Service Lead for Procurement and Commissioning. [CPR-68, CPR-70, CPR-10] Owner: Service Lead for Procurement and Commissioning or their delegate.

**T-03.2. Test.** For each supplier drawn in T-03.1, and each unmatched supplier brought into T-03.1 from T-02.1, whose contract falls in a band that requires a notice, obtain the CDP or Contracts Finder notice and its approval; compare the notice with the register entry. Pass if a notice was published and approved by the Service Lead, or the route used did not require one. [CPR-68, CPR-70, CPR-10, metric:$.tests.off_contract.suppliers_tested]  
**Evidence to inspect:** Published contract notice, its approval record and the procurement route recorded for the contract.  
**Sample:** Examines the notices for the suppliers drawn in T-03.1 and the unmatched suppliers brought in from T-02.1; no further payments are pulled.


## R-04: Spend with suppliers whose notices have all expired [9 (High; Medium - High)]

**Audit objective.** To confirm that spend with suppliers whose matched notices had all ended before the period was covered by an approved extension or a replacement award.

**C-04.1. Expected control.** Any extension of an existing contract that provides for it is approved by the S151 Officer before the extended term begins. [CPR-76] Owner: S151 Officer.

**T-04.1. Test.** For each sampled supplier, obtain the contract, any extension and its approval; compare the extended term with the payment dates. Pass if an S151-approved extension covers the payment dates. Apply the same step, with no further payments pulled, to every supplier in expired-notice-spend.csv that an earlier test already drew, so every supplier in this population has its extension approval tested. [CPR-76, metric:$.tests.expired_notice_spend.suppliers]  
**Evidence to inspect:** Original contract, extension letter and the S151 Officer's approval.  
**Sample:** 6 items from `expired-notice-spend.csv`, where dominant_tag = general_procurement, largest annualised_estimate first, 2 payments per supplier, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, (only 6 available); 7 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P03_-_published.xlsx:704` | 2026-06-16 | Hope & Clay (Construction) Ltd | £91,306.75 | Environment |
| 2 | `Over500_2026_P02_-_published.xlsx:467` | 2026-05-08 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 2 | `Over500_2026_P03_-_published.xlsx:531` | 2026-06-10 | G7 BUSINESS SOLUTIONS LIMITED | £5,469.78 | Finance, Property & Procurement |
| 3 | `Over500_2026_P02_-_published.xlsx:459` | 2026-05-15 | CACI Limited | £12,071.67 | Children's Social Care |
| 4 | `Over500_2026_P03_-_published.xlsx:686` | 2026-06-22 | Morton Pattison Ltd | £1,102.00 | Environment |
| 5 | `Over500_2026_P03_-_published.xlsx:821` | 2026-06-03 | Davis and Associates Consultancy Limited | £800.00 | Chief Executive |
| 6 | `Over500_2026_P04_-_published.xlsx:58` | 2026-07-20 | Tactical Facilities Management Ltd | £681.94 | Development & Housing |

**C-04.2. Expected control.** A replacement award is notified and recorded on the Council Contract Register before spend continues under it. [CPR-37]

**T-04.2. Test.** For each supplier drawn in T-04.1, or brought into T-04.1 from earlier tests, that has no approved extension, obtain the contract register for a replacement award; compare its start date with the payment dates. Pass if a replacement award on the register covers the payment dates. [CPR-37]  
**Evidence to inspect:** Contract register entry and award record for any replacement contract.  
**Sample:** Examines the register for the suppliers drawn in T-04.1 and those brought in from earlier tests; no further payments are pulled.


## R-05: Spend running above the awarded contract value [9 (High; Medium - High)]

**Audit objective.** To confirm that spend running above the awarded contract value was covered by a variation approved in advance, and that the award values on the register are current.

**C-05.1. Expected control.** A variation of scope of a contract below the Threshold has prior written approval from the Monitoring Officer and S151 Officer. [CPR-77] Owner: Monitoring Officer and S151 Officer.

**T-05.1. Test.** For each sampled supplier, obtain the contract, its awarded value and any variation; compare the cumulative spend and the variation dates with the award. Pass if a variation with prior written Monitoring Officer and S151 Officer approval covers the spend above the award, or the register's award value is shown to be out of date and is corrected. Apply the same step, with no further payments pulled, to every flagged supplier in spend-vs-award.csv that an earlier test already drew, so every flagged supplier has its variation approval tested. The source file carries no tag column, so this sample is not filtered to general procurement; flagged contracts of any type are drawn. [CPR-77, metric:$.tests.spend_vs_award.flagged]  
**Evidence to inspect:** Contract, award value, variation records and their approvals; the contract register entry.  
**Sample:** 7 items from `spend-vs-award.csv`, where flag = True, largest ratio first, 2 payments per supplier, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-04.1, (only 7 available); 12 transactions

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

**C-05.2. Expected control.** A variation of a contract above the Threshold is approved by the relevant board after an extension report recommended by the Monitoring Officer and S151 Officer. [CPR-78] Owner: relevant board, on recommendation from Monitoring Officer and S151 Officer.

**T-05.2. Test.** For each supplier drawn in T-05.1, or brought into T-05.1 from earlier tests, whose contract may exceed the Threshold, obtain the board report and minutes approving the variation; compare the approval date with the date spend passed the award. Because the Threshold is not supplied, record both possible routes. Pass if the board approved the variation on an extension report before the spend exceeded the award. [CPR-78]  
**Evidence to inspect:** Extension report, board minutes and the Monitoring Officer and S151 Officer recommendation.  
**Sample:** Examines board approvals for the suppliers drawn in T-05.1 and the flagged suppliers brought in from earlier tests; no further payments are pulled.


## R-09: Key Decision and delegated approvals at the higher bands [8 (High; Medium - High)]

**Audit objective.** To confirm that the largest general procurement awards were approved at the App A band their value requires, including the Key Decision and Executive approvals, before award.

**C-09.1. Expected control.** An award in App A row 3 is taken as a Key Decision by the relevant Service Director in consultation with the Portfolio Holder, with a written report approved by the board and Call-In and Forward Plan followed. [CPR-04, CPR-64] Owner: relevant Service Director in consultation with the relevant Portfolio Holder (Key Decision).

**T-09.1. Test.** For each sampled supplier, obtain the contract and its total value and identify its App A band; for row 3 awards obtain the Key Decision record, the board report and the Forward Plan entry. Pass if the Key Decision was taken by the named approver, in consultation with the Portfolio Holder, before award. Apply the same step, with no further payments pulled, to the suppliers already drawn in T-03.1 and to the windows drawn in T-02.1 whose total may fall in App A row 3 or above, so the largest general procurement spend is tested for its App A approval as well as its register entry. [CPR-64, CPR-04, metric:$.tests.threshold_clustering.t_500000.payments, metric:$.tests.split_purchases.t_500000.general_procurement_windows]  
**Evidence to inspect:** Contract and total value, Key Decision record, board report and Forward Plan entry.  
**Sample:** 5 items from `high-value-suppliers.csv`, where match_class = ['exact', 'near_contain', 'near_ratio'], dominant_tag = general_procurement, largest annualised_estimate first, 2 payments per supplier, excluding suppliers and rows already drawn in T-02.1, T-01.1, T-01.2, T-06.1, T-06.2, T-03.1, T-04.1, T-05.1; 9 transactions

| # | Row ID | Date | Supplier | Amount | Service |
|---|---|---|---|---|---|
| 1 | `Over500_2026_P02_-_published.xlsx:669` | 2026-05-26 | ASCIA CONSTRUCTION LIMITED | £332,579.29 | Education & SEND |
| 2 | `Over500_2026_P02_-_published.xlsx:478` | 2026-05-20 | Education Software Solutions Limited | £95,536.35 | Transformation, Customer & ICT |
| 2 | `Over500_2026_P02_-_published.xlsx:479` | 2026-05-20 | Education Software Solutions Limited | £14,794.00 | Transformation, Customer & ICT |
| 3 | `Over500_2026_P03_-_published.xlsx:688` | 2026-06-01 | R&A Haines Building Contractors | £20,332.89 | Development & Housing |
| 3 | `Over500_2026_P03_-_published.xlsx:742` | 2026-06-30 | R&A Haines Building Contractors | £18,707.55 | Development & Housing |
| 4 | `Over500_2026_P02_-_published.xlsx:668` | 2026-05-27 | FELTHAM CONSTRUCTION LTD | £53,862.11 | Education & SEND |
| 4 | `Over500_2026_P04_-_published.xlsx:1286` | 2026-07-28 | FELTHAM CONSTRUCTION LTD | £22,117.25 | Community Services |
| 5 | `Over500_2026_P04_-_published.xlsx:627` | 2026-07-01 | SUMMIT CONTRACTORS BUILD LTD | £30,988.65 | Development & Housing |
| 5 | `Over500_2026_P02_-_published.xlsx:747` | 2026-05-18 | SUMMIT CONTRACTORS BUILD LTD | £18,425.00 | Development & Housing |

**C-09.2. Expected control.** An award in App A row 4 is approved by the Executive. [CPR-65] Owner: Executive.

**T-09.2. Test.** For each supplier drawn in T-09.1, and each supplier or window brought into T-09.1 from T-03.1 and T-02.1, whose contract falls in App A row 4, obtain the Executive minute approving the award; compare its date with the award date. Pass if the Executive approved the award before it was made. [CPR-65]  
**Evidence to inspect:** Executive minutes and the award record.  
**Sample:** Examines Executive approvals for the suppliers drawn in T-09.1 and those brought in from T-03.1 and T-02.1; no further payments are pulled.

**C-09.3. Expected control.** Every contract rests on a decision of the Council, the Executive or a decision maker within the Scheme of Delegation, obtained under Appendix A before award. [CPR-02, CPR-05] Owner: the Council, the Executive, or a decision maker within the Council’s Scheme of Delegation.

**T-09.3. Test.** For each supplier drawn in T-09.1, and each supplier or window brought into T-09.1 from T-03.1 and T-02.1, obtain the delegated-decision record behind the contract; compare the decision maker with the Scheme of Delegation and Appendix A. Pass if the decision maker had authority for the contract value and decided before award. [CPR-02, CPR-05]  
**Evidence to inspect:** Delegated-decision record and the Scheme of Delegation.  
**Sample:** Examines the decision records for the suppliers drawn in T-09.1 and those brought in from T-03.1 and T-02.1; no further payments are pulled.


## Prepared-by-client (PBC) request list

Derived from the test steps above. Each item names the tests that need it.

| # | Risk | Item requested | For tests |
|---|---|---|---|
| 1 | R-02 | purchase orders and invoices for the sampled payments | T-02.1 |
| 2 | R-02 | requisition records for the sampled payments | T-02.1 |
| 3 | R-02 | contract register entry for each sampled supplier | T-02.1 |
| 4 | R-02 | Procurement Portal invitation log for the sampled windows | T-02.2 |
| 5 | R-02 | quotes or tender record for the sampled windows | T-02.2 |
| 6 | R-02 | waiver or exception report and its approval, where one is relied on | T-02.2 |
| 7 | R-02 | delegated-decision record for each sampled window | T-02.3 |
| 8 | R-02 | board report approving the award, where App A requires one | T-02.3 |
| 9 | R-01 | purchase orders and invoices for the sampled payments | T-01.1, T-01.2 |
| 10 | R-01 | Procurement Portal invitation log for the related requirement | T-01.1 |
| 11 | R-01 | quotes or tender record for the related requirement | T-01.1 |
| 12 | R-01 | contract notice for the related requirement | T-01.1 |
| 13 | R-01 | waiver or exception report and its approval, where one is relied on | T-01.1 |
| 14 | R-01 | quote obtained for the related requirement | T-01.2 |
| 15 | R-01 | evaluation criteria issued with the invitation | T-01.3 |
| 16 | R-01 | evaluation scoring record | T-01.3 |
| 17 | R-01 | award decision record | T-01.3 |
| 18 | R-06 | purchase orders and invoices for the sampled payments | T-06.1, T-06.2 |
| 19 | R-06 | credit notes or refund records for any recovered duplicate | T-06.1, T-06.2 |
| 20 | R-06 | accounts payable duplicate-check report for the period | T-06.1 |
| 21 | R-03 | contract register entry for each sampled supplier | T-03.1 |
| 22 | R-03 | framework call-off or exemption record, where one is relied on | T-03.1 |
| 23 | R-03 | purchase orders and invoices for the sampled payments | T-03.1 |
| 24 | R-03 | contract notice for each sampled supplier's contract | T-03.2 |
| 25 | R-03 | notice approval by the Service Lead for Procurement and Commissioning | T-03.2 |
| 26 | R-04 | contract and any extension for each sampled supplier | T-04.1 |
| 27 | R-04 | S151 Officer approval of the extension | T-04.1 |
| 28 | R-04 | purchase orders and invoices for the sampled payments | T-04.1 |
| 29 | R-04 | contract register entry for any replacement award | T-04.2 |
| 30 | R-04 | award decision record for the replacement contract | T-04.2 |
| 31 | R-05 | contract and variation records for each sampled supplier | T-05.1 |
| 32 | R-05 | Monitoring Officer and S151 Officer approval of the variation | T-05.1 |
| 33 | R-05 | purchase orders and invoices for the sampled payments | T-05.1 |
| 34 | R-05 | extension report and board minutes approving the variation | T-05.2 |
| 35 | R-09 | contract and total contract value for each sampled supplier | T-09.1 |
| 36 | R-09 | Key Decision record and Forward Plan entry | T-09.1 |
| 37 | R-09 | board report approving the award | T-09.1 |
| 38 | R-09 | purchase orders and invoices for the sampled payments | T-09.1 |
| 39 | R-09 | Executive minute approving the award | T-09.2 |
| 40 | R-09 | delegated-decision record for each sampled contract | T-09.3 |
| 41 | R-09 | Scheme of Delegation in force during the period | T-09.3 |
