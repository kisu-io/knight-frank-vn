# SKILL.md — Agent Team Orchestration

**Skill:** agent-team-orchestration  
**Source:** ClawHub (arminnaimi/agent-team-orchestration)  
**Role:** Production playbook for running multi-agent teams

---

## Quick Start: Minimal 2-Agent Team

Builder + Reviewer. The simplest useful team.

### 1. Define Roles

| Role | Purpose | Model |
|------|---------|-------|
| **Orchestrator** (Oculus) | Route tasks, track state, report results | minimax-m2.7:cloud |
| **Builder** (Saul/Mr. Robot) | Execute work, produce artifacts | qwen3.5:cloud / kimi-k2.5:cloud |
| **Reviewer** | Verify quality, push back on gaps | kimi-k2.5:cloud |

### 2. Task Flow

1. Create task record → 2. Spawn builder → 3. Builder produces artifact → 4. Reviewer checks → 5. Orchestrator ships/done

### 3. Handoff Format

```
✅ What was done: [summary]
📍 Artifacts at: [exact paths]
🔍 Verify with: [commands/criteria]
⚠️ Known issues: [risks]
➡️ Next: [clear action]
```

---

## Task Lifecycle

```
Inbox → Assigned → In Progress → Review → Done | Failed
```

Rules:
- **Orchestrator owns state transitions**
- Every transition gets a comment (who, what, why)
- Failed is valid — capture why and move on

---

## Cross-Role Reviews

- Builders review specs → "Is this feasible? What's missing?"
- Reviewers check builds → "Does this match spec? Edge cases?"
- Orchestrator reviews priorities → "Is this the right work right now?"

**Skip review = quality degrades within 3-5 tasks. Every time.**

---

## Common Pitfalls (Avoid!)

| Pitfall | Fix |
|---------|-----|
| Spawning without output paths | Always specify exact artifact path |
| No review step | Every artifact gets one set of eyes |
| Silent agents | Require comments: start, blocker, handoff, completion |
| Wrong capability assignment | Check agent capabilities before routing |
| Orchestrator doing execution | Route and track — don't execute |

---

## When to Read References

| File | Read when... |
|------|--------------|
| [references/team-setup.md](references/team-setup.md) | Defining agents, roles, models, workspaces |
| [references/task-lifecycle.md](references/task-lifecycle.md) | Designing task states, transitions |
| [references/communication.md](references/communication.md) | Setting up agent communication channels |
| [references/patterns.md](references/patterns.md) | Implementing specific workflows |

---

## Current Team (Keezhu's Setup)

```
Oculus (Orchestrator)
├── Saul (Legal Builder)
│   └── Model: qwen3.5:cloud
│   └── Specialty: Vietnamese land law
│
└── Mr. Robot / coder (Coding Builder)
    └── Model: kimi-k2.5:cloud
    └── Specialty: Code generation, debugging
```

**Searlock** (Reviewer) — Quality assurance
    └── Model: kimi-k2.5:cloud
    └── Specialty: Edge cases, completeness, feasibility

---

## Tagline

> *"Every task moves through a defined lifecycle. Skip the review step and quality degrades within 3-5 tasks. Every time."*
