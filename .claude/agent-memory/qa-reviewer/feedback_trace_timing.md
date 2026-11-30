---
name: feedback-trace-timing
description: Trace check fails with "challenges.md missing" on every pack until the challenger writes its file at the end; expected, not the planner's fault
metadata:
  type: feedback
---

Before CHALLENGER DONE, check_trace prints "FAIL  challenges.md missing" on every PACK READY, because the challenger writes challenges.md only at the end.

**Why:** challenges.md belongs to the challenger. It is not one of the planner's files or the inputs, so neither the planner nor the lead can fix it mid-run.

**How to apply:** still send the planner `QA vN: FAIL trace: ...` exactly as printed, adding that it needs no plan change. If it persists after several rounds, tell the lead. The final run after both DONE messages is the only one that decides the verdict.

The harness forces a SubagentHandback after every wake-up, so each handback is an interim status report. Keep the run history in every one so the lead can resume you with full context.
