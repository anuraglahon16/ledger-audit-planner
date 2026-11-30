# DESIGN.md: Ledger

## Components

I divided the harness into three skills, three sub-agents, three teammates, deterministic Python scripts and two human approval gates.

The skills define reusable methods for rule extraction, risk assessment and audit planning. I kept the risk assessment method separate from the risk-assessor agent because the methodology should remain consistent even if the agent or model changes.

The spend analyst, findings analyst and risk assessor are sub-agents because they perform specialized tasks and produce structured outputs without requiring continuous communication.

I used a team for the planner, challenger and QA reviewer because audit planning requires multiple rounds of feedback. The challenger needs to communicate directly with the planner and verify whether its recommendations were implemented.

Python handles calculations and validation, while the human auditor retains authority over risk approval and final sign-off.

## Responsibilities

Each agent has a specific responsibility and owns its respective output files.

- The spend analyst writes and executes Python to analyze payments and produces analytics.json.
- The findings analyst extracts historical audit evidence and produces history.json.
- The risk assessor combines the evidence and produces risk-ratings.json but cannot approve its own risk assessments.
- The planner owns audit-plan.json and cannot independently change the approved audit scope.
- The challenger owns challenges.md and reviews structured summaries without executing shell commands.
- The QA reviewer runs deterministic checks and maintains review.md. It is prohibited from modifying the audit plan by its brief and the file-ownership rules (checked from the transcripts), not by its tool permissions, which include Write and Edit.
- The human auditor controls risk approval and final sign-off.

Agent tool lists (`tools:` in `.claude/agents/`):

- spend-analyst, findings-analyst, risk-assessor: Read, Write, Edit, Bash, PowerShell
- planner, qa-reviewer: Read, Write, Edit, Bash, PowerShell, SendMessage
- challenger: Read, Write, SendMessage (no command tool)

During implementation, I encountered an operating-system compatibility issue because the analytical agents were configured with Bash but were running on Windows. Adding PowerShell to the relevant agent tool lists resolved the issue.

Financial calculations must come from Python, not from the model.

## Communication

I used structured files for communication between sub-agents and direct messages for communication within the agent team.

JSON files provide persistent, reproducible handoffs and allow downstream agents to consume validated outputs without loading entire datasets into their context.

The planning team uses messages such as PACK READY, CHALLENGE, RESPONSE and DONE because the planning process requires iterative feedback.

Human decisions are recorded in auditor-comments.md and review.md.

When an input is missing, malformed or fails validation, the workflow stops or returns the issue to the responsible component. For example, a manually entered financial figure caused the numbers check to fail. The team paused until the auditor corrected the input, after which the pack was rebuilt and validated.

## State

The original procurement documents and payment records are treated as read-only source evidence through the project instructions and the integrity checks (`eval/integrity.json`), not through operating-system write restrictions. Structured analytical outputs are stored in outputs/, with each agent responsible for its own files.

The auditor's decisions are authoritative for determining the approved audit scope. The risk register and audit planning documents are derived outputs that can be regenerated from their structured inputs.

Revision numbers distinguish different versions of the risk register and planning pack.

During revision 2, R-03 was expanded to include agency-staff procurement while the existing R-07 amendment and R-08 exclusion were preserved.

The challenger initialized a fresh challenge file to prevent stale results from influencing the new QA review.

Agent memory stores operational lessons, such as PDF extraction issues, but is never treated as audit evidence.

## Trade-offs

1. Deterministic validation versus LLM flexibility:
   Python verification improves reproducibility and reduces unsupported claims. However, even a legitimate rounded financial figure can fail validation if it cannot be traced to an approved numerical source.

2. Specialized agents versus a single agent:
   Separating responsibilities improves independent review and context management, but introduces additional execution time, token consumption and coordination overhead.

3. File-based state versus a database:
   Files make the workflow transparent and easy to inspect, reproduce and version. However, stale files can affect downstream validation unless ownership and revision management are enforced.

4. Restricted challenger permissions:
   Preventing the challenger from executing commands strengthens separation of duties, but limits its ability to independently verify analytical claims. I am unsure whether this restriction is too strict. A controlled, read-only analytical query tool could potentially improve verification without giving the challenger unrestricted execution access.

5. Deployment configuration exception (`vercel.json`):
   The provided `vercel.json` is a protected file (hashed in `eval/integrity.json`). Vercel rejected it on both an API deployment and the Git-triggered deployment of commit e0381eb, with `400 invalid_header: Header at index 0 has invalid source pattern "/(evals/report.json|data/(.*))"`; no deployment was created. Commit f666d84 split that one header rule into two rules with the same headers (`/evals/report.json` and `/data/(.*)`), after which the production deployment built and `eval/grade_url.py` reported every re-derivable number reproduced. Build command, output directory and cleanUrls are unchanged. This modifies a provided file, so the integrity check will flag it; course staff approval is pending.

