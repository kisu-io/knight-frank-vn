# Task Lifecycle Reference

## Task States

```
Inbox → Assigned → In Progress → Review → Done | Failed
```

## State Definitions

| State | Description | Who transitions |
|-------|-------------|-----------------|
| **Inbox** | Task created, not yet routed | User creates, Oculus logs |
| **Assigned** | Agent picked up, work about to start | Orchestrator spawns |
| **In Progress** | Agent actively working | Agent reports at start |
| **Review** | Artifact produced, awaiting review | Orchestrator transitions |
| **Done** | Review passed, task complete | Orchestrator marks |
| **Failed** | Blocked, error, or rejected | Orchestrator marks |

## Transition Rules

1. **Orchestrator owns state transitions**
   - Don't rely on agents to update their own status
   - Oculus tracks and transitions

2. **Every transition gets a comment**
   - Who: agent name
   - What: action taken
   - Why: context/reason

3. **Failed is a valid end state**
   - Capture why
   - Document blocker
   - Move on or escalate

## Required Comments

Agents must comment at:
- **Start:** "Starting task X..."
- **Blocker:** "Blocked on Y because..."
- **Handoff:** "Handing off to Z with..."
- **Completion:** "Done: artifacts at..."

**If an agent goes silent, assume it's stuck.**

## Example Task Flow

| Time | Event | State | Comment |
|------|-------|-------|---------|
| T0 | User asks legal analysis | Inbox | "Land law question from Bach Tran" |
| T1 | Oculus spawns Saul | Assigned | "Routing to Saul (legal)" |
| T2 | Saul starts work | In Progress | "Starting analysis of document..." |
| T3 | Saul produces artifact | Review | "Analysis complete at /tmp/saul_analysis.md" |
| T4 | Oculus reviews output | Done | "Shipped to user" |

## Stuck Task Checklist

If a task seems stuck:

1. Check last comment timestamp
2. Check agent session status (sessions_list)
3. If >5 min silent: poll or kill/retry
4. Log blocker reason
5. Reassign or escalate

## Common Blockers

| Blocker | Resolution |
|---------|------------|
| Agent timeout | Kill, reassign, document |
| Rate limit | Wait, retry with backoff |
| Missing context | Provide file paths, re-spawn |
| Capability mismatch | Reassign to correct agent |
| Output path error | Specify exact path, re-run |
