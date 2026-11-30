---
name: feedback-trace-timing
description: Trace check fails with "challenges.md missing" on every pack until the challenger writes its file at the end; expected, not the planner's fault
metadata:
  type: feedback
---

Before CHALLENGER DONE, check_trace prints "FAIL  challenges.md missing" on every PACK READY, because the challenger writes challenges.md only at the end.

**Why:** challenges.md belongs to the challenger. It is not one of the planner's files or the inputs, so neither the planner nor the lead can fix it mid-run.

**How to apply:** still send the planner `QA vN: FAIL trace: ...` exactly as printed, adding that it needs no plan change. If it persists after several rounds, tell the lead. The final run after both DONE messages is the only one that decides the verdict.

Also, if a challenges.md from an earlier run is still on disk, trace can PASS on v1 because it is reading the stale file. Don't treat an early PASS as final. Only the run after both DONE messages counts. If DONE messages are slow to arrive, ask the planner and challenger directly whether they have sent DONE. That is quicker than waiting in sleep loops.

Input-failure deadlock: when the only failure comes from an input (e.g. an auditor Comment the builder copies into the memo), the planner withholds PLANNER DONE and sends PLANNER BLOCKED, so review.md can't be written yet. Don't write it early. Hold, keep a run after CHALLENGER DONE in the history, and wait for the lead or auditor to fix the input (expect a new PACK READY) or tell you to finish.

Teammate names can be rebound to new agents between team runs. If SendMessage says a name now resolves to a different ref, send to the new ref when it matches the agent that sent this run's PACK READY.

The harness forces a SubagentHandback after every wake-up, so each handback is an interim status report. Keep the run history in every one so the lead can resume you with full context.
