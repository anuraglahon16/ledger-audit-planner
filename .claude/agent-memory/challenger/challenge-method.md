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
