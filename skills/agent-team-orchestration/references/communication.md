# Communication Reference

## Async vs Sync Communication

### Async (Default)
- Task description in spawn prompt
- Agent works independently
- Returns result on completion
- Oculus reviews and reports

**Use when:** Task is well-defined, no immediate clarifications needed

### Sync (Chat/Thread)
- Agent in persistent session
- Back-and-forth for clarification
- Real-time collaboration

**Use when:** Requirements unclear, need iterative refinement

## Current Setup (Telegram)

```
Telegram Group "Oculus"
├── Oculus (main) — responds to @mentions
├── Saul (sub-agent) — DM @saul_ai_bot or spawned by Oculus
└── Mr. Robot (sub-agent) — spawned by Oculus for coding
```

## Handoff Format

When passing work between agents, include:

```
✅ What was done: Summary of changes/output
📍 Artifacts at: Exact file paths
🔍 Verify with: Test commands or acceptance criteria
⚠️ Known issues: Anything incomplete or risky
➡️ Next: Clear next action for receiving agent
```

**Bad:** "Done, check the files."  
**Good:** "Built auth module at /shared/artifacts/auth/. Run `npm test auth` to verify. Known issue: rate limiting not implemented. Next: reviewer checks error handling."

## Artifact Paths

### Shared Directory Structure

```
/tmp/
├── saul_analysis.md          # Saul legal outputs
├── ocr_result.txt            # OCR processing
└── [task-id]/                # Task-specific folders
    ├── input/
    └── output/

/home/saul-ai/.openclaw/workspace/
├── skills/                   # Installed skills
└── [project-specific]/       # Project workspaces
```

### Path Rules

1. **Always specify exact output path** in spawn prompt
2. **Use predictable structure** — others must find artifacts
3. **Document location** in completion message
4. **Clean up old artifacts** periodically

## Cross-Agent Messaging

### From Parent (Oculus) to Sub-agent

```javascript
sessions_spawn({
  runtime: "subagent",
  agentId: "saul",        // or "coder"
  task: "...",
  env: { ... }
})
```

### From Sub-agent to Parent

On completion, sub-agent returns result → Oculus receives → reports to user.

### Direct Sub-agent Chat (DM)

Saul has dedicated Telegram bot @saul_ai_bot — direct messages bypass Oculus.
**Use for:** Quick questions, clarifications, legal discussion without main context.

## Silence = Stuck

If an agent goes silent:
- >5 minutes in async mode → assume stuck
- Check `sessions_list` for status
- Poll or kill/retry

## Response Format

### When Completing Task

```
**Task:** [name]
**Status:** ✅ Done | ❌ Failed
**Artifacts:** [paths]
**Summary:** [what was done]
**Next:** [if applicable]
```

### When Blocked

```
**Task:** [name]
**Status:** 🚧 Blocked
**Reason:** [why]
**Needs:** [what to unblock]
```
