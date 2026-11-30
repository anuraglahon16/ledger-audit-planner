---
name: challenge-method
description: How-to lessons for challenging the audit planning pack - which challenge kinds land, round-two pitfalls, format rules for challenges.md
metadata:
  type: feedback
---

- Compare sampled row IDs across tests in the rendered audit-program.md. Exclusions often run only within a risk, so the same rows can be pulled twice across risks. This challenge lands because it is concrete.
  **Why:** the memo may claim each payment is examined once when that is only true within a risk.
  **How to apply:** in round one, list the duplicated row IDs and the test pairs.
- Cross-risk exclusions have a side effect: the biggest suppliers drop out of later risks' samples (register, extension, variation, App A tests). Use round two to ask for "also examine the already-drawn suppliers, no new payments pulled". Planners accept this pattern.
- Check every control's cited rule against the rule's required_action in rules.json. A rule cited for a duty it does not impose is an easy, valid control challenge.
- Pass conditions of the form "a record exists" cannot detect the failure. Ask for the specific count, notice or approver the rule names.
- A pass that rests on a waiver needs the waiver-approval rules cited and tested, even when the waivers risk is out of scope.
- Budget-fit and rating points go to the auditor. The planner cannot add pack counts to the memo through placeholders, because placeholders resolve only against analytics.json.
- Verify each accepted change in the re-rendered pack before marking it resolved. PACK READY can arrive after the RESPONSE messages.
- challenges.md: exactly 8 columns, no pipe character inside cells, quote the planner's response with ellipses, status only resolved, declined or "for the auditor".
- Use row IDs rather than supplier names in challenges, to keep the language as indicators.
- Removing a cross-risk exclusion (to reach the largest candidates) can concentrate a sample on one or two suppliers. In round two, check the distinct-supplier count and ask for distinct_by supplier_norm plus a no-new-pull step for the remaining groups.
- Scan sample supplier names for public bodies that the inter-authority regex missed (abbreviated names). Asking for a where_not_match filter lands.
- An exemption-based test (placements) should first confirm that the payment falls within the exemption's listed services; otherwise it cannot detect a missed competition.
- Check every rule the register's justifications cite against the controls. A rule that is cited only by the register is a valid coverage challenge.
- Widening a risk's population beyond its approved statement (another tag) comes back "for the auditor"; frame it as scope from the start.
- Quoting a planner response that contains a regex with a pipe breaks the table, so paraphrase the pattern inside the quote.
- When the auditor adds a separate sample at the gate, check that the cross-risk approval tests (Executive and Key Decision) also pull from the new test. New tests are easily left out of earlier "brought in from" lists.
- After a distinct_by change, a supplier newly drawn by one test drops out of a later risk's sample. Check that the later test's no-new-pull step covers suppliers drawn in every earlier test, not just one.
- A control saying "the Rules name no owner" while it cites a rule with an approver is an easy control challenge.
- Fallback routes inside exemption tests often cover the quote bands only. Check the CDP notice and full-tender rows too.
- Teammate messages can arrive only after a forced handback. Hand back a status report, then continue once resumed. Never write challenges.md with an open row.
