# Two trajectories

## Successful: findings-analyst-20261130T163212-a9df3c

The findings analyst ran for 199 seconds, completed 27 tool calls and encountered two errors.

The agent extracted text from four committee PDF documents using PowerShell and Python. It examined historical audit findings, reviewed the council's risk scoring methodology and created build_history.py to generate history.json.

At tool call 19, the quote check inside the agent's own build_history.py rejected an incorrect quotation from the risk matrix on page 18 ("Low Moderate High High High 3 6 9 12 15" not found on p18). The agent attempted to correct the extraction, but the same build_history.py check failed again at tool call 22.

The agent investigated the failure, corrected the extraction and removed the unsupported discrepancy. At tool call 24, build_history.py wrote history.json and verify_history.py, run for the first time, returned ALL CHECKS PASSED.

### What went right

The deterministic pre-check inside build_history.py prevented an incorrect quotation from becoming part of the audit evidence; verify_history.py, the second line of defence, then passed on its first execution. Instead of ignoring the error, the agent identified the problem, corrected its output and repeated the verification until it passed.

### What changed

The agent corrected build_history.py and updated its operational memory in:

.claude/agent-memory/findings-analyst/pdf-text-quirks.md

The memory update preserved lessons about PDF extraction for future executions.

### What I learned

This trajectory demonstrates that an agent can encounter errors and still successfully complete its task. Deterministic validation provides reliable feedback and enables agents to recover from mistakes without requiring constant human intervention.

It also demonstrates the importance of verifying extracted information against original source documents. Without the pre-check in build_history.py (with verify_history.py as the second line of defence), the incorrect risk matrix quotation could have propagated into the risk register and affected downstream audit planning.

Agent memory is useful for retaining operational lessons, but it should never replace verified source evidence.

## Failing: spend-analyst-20261130T162915-a12dd5

The spend analyst ran for 15 seconds, completed three tool calls and recorded zero tool errors.

The agent first read scripts/analyse.py and then scripts/selfcheck.py. However, it could not execute either script because its configured Bash tool was unavailable in the Windows environment.

The agent reported the blocker to the lead through SubagentHandback and terminated without producing the required analytical outputs.

### What went wrong

The agent's instructions were sufficient, but its execution environment did not provide the required command tool. The original tool configuration did not account for compatibility between macOS and Windows.

Although the run terminated with a status of done and reported zero tool errors, it failed to complete its assigned task.

### What changed

PowerShell was added to the tools configuration in:

.claude/agents/spend-analyst.md

The same configuration change was applied to four other affected agent definitions, followed by a VS Code restart.

The spend analyst was executed again in:

spend-analyst-20261130T163212-a47c42

The subsequent run successfully executed the analytical scripts and passed all seven self-checks.

### What I learned

Agent performance depends on both the quality of its instructions and the availability of compatible execution tools.

A successful termination status does not necessarily indicate successful task completion. Agents should be evaluated based on whether they produce the required outputs and satisfy deterministic acceptance criteria.

I also learned that reporting a blocker is preferable to generating unsupported results. Tool availability and operating system compatibility should be validated before starting an automated workflow.

The contrast between these two trajectories demonstrates that zero recorded errors does not guarantee success, while recoverable errors do not necessarily indicate failure. The most important measure of agent reliability is verified task completion.
