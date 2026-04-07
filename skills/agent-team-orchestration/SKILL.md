# SKILL.md — Agent Team Orchestration

**Skill:** agent-team-orchestration  
**Source:** ClawHub (arminnaimi/agent-team-orchestration)  
**Role:** Production playbook for running multi-agent teams

---

## ⚠️ Mandatory Review Rule

**EVERY artifact must pass through Searlock before delivery.**

```
Task → Builder → Artifact → Searlock Review → Ship
```

Skip review = quality degrades within 3-5 tasks. Every time.

---

## 1. Define Roles

| Role | Purpose | Model | Agent |
|------|---------|-------|-------|
| **Orchestrator** | Route tasks, track state, report results | minimax-m2.7:cloud | Oculus |
| **Builder** | Execute work, produce artifacts | qwen3.5:cloud / kimi-k2.5:cloud | Saul / Mr. Robot |
| **Reviewer** | Verify quality, push back on gaps | kimi-k2.5:cloud | **Searlock** |
| **Finance** | Deal structuring, IRR/ROI | qwen3.5:cloud | NOVA |

---

## 2. Task Flow (Mandatory)

```
Inbox → Assigned → In Progress → Review (Searlock) → Done | Failed
```

### Step-by-step:

1. **User request** → Add to TASKS.md (Inbox)
2. **Spawn builder** → Update TASKS.md (Assigned → In Progress)
3. **Builder produces artifact** → Update TASKS.md (In Progress → Review)
4. **Route to Searlock** → Spawn searlock to review artifact
5. **Searlock approves** → Update TASKS.md (Review → Done)
6. **Deliver to user**

---

## 3. Task Board (TASKS.md)

Every task goes through TASKS.md:

```
## Inbox
- [TASK-001] Mô tả | Created: timestamp

## In Progress
- [TASK-001] Saul analyzing... | Started: timestamp

## Review
- [TASK-001] Awaiting Searlock review | Artifact: /path/to/file

## Done
- [TASK-001] Completed | Delivered: timestamp

## Failed
- [TASK-001] Failed reason | Blocked: ...
```

**Rule:** If task silent >1 hour → check agent status, update TASKS.md

---

## 4. Memvid Ingest

After artifact produced AND after review approved:

```bash
memvid put ~/.openclaw/workspace/memory/oculus-archive.mv2 \
  --input /path/to/artifact.md \
  --title "Task-001: Artifact Name" \
  --tag type=artifact,agent=saul,date=YYYY-MM-DD
```

**Auto-ingest:** Every completed task → ingest into memvid for long-term retrieval

---

## 5. Handoff Format

When passing work between agents:

```
✅ What was done: [summary]
📍 Artifacts at: [exact paths]
🔍 Verify with: [commands/criteria]
⚠️ Known issues: [risks]
➡️ Next: [clear action for next agent]
```

---

## 6. Cross-Role Reviews

| Review Type | Who does it | Checks |
|-------------|-------------|--------|
| Spec review | Builder | "Is this feasible? What's missing?" |
| Build review | Searlock | "Does this match spec? Edge cases?" |
| Priority review | Oculus | "Is this the right work right now?" |
| Compliance review | Saul (legal) | "Does this meet legal requirements?" |
| Financial review | NOVA | "IRR/ROI analysis complete?" |

---

## 7. Current Team

```
Oculus (Orchestrator) — minimax-m2.7:cloud
├── Saul ⚖️ — Legal Builder — qwen3.5:cloud
│   └── Specialty: Vietnamese land law
├── Mr. Robot 💻 — Coding Builder — kimi-k2.5:cloud
│   └── Specialty: Code generation, debugging
├── Searlock 🔍 — Reviewer — kimi-k2.5:cloud
│   └── Specialty: Quality assurance, edge cases
└── NOVA 📊 — Finance — qwen3.5:cloud
    └── Specialty: IRR/ROI, deal structuring
```

---

## 8. Spawn Commands

| Agent | Command |
|-------|---------|
| Saul | `runtime=subagent, agentId=saul` |
| Mr. Robot | `runtime=subagent, agentId=coder` |
| Searlock | `runtime=subagent, agentId=searlock` |
| NOVA | `runtime=subagent, agentId=nova` |

---

## 9. Anti-Patterns (STRICTLY AVOID!)

| Anti-Pattern | Fix |
|--------------|-----|
| Skip review step | EVERY artifact → Searlock |
| No TASKS.md entry | New task → TASKS.md immediately |
| No memvid ingest | After Done → ingest immediately |
| Silent agents | Comment at: start, blocker, handoff, completion |
| Orchestrator doing execution | Route and track — don't execute |
| Single agent for multi-domain | Use Handoff Chain: legal → code → review |

---

## 10. Workflow Selection

| Task Type | Pattern |
|-----------|---------|
| Legal analysis | User → Oculus → Saul → Searlock → User |
| Code task | User → Oculus → Mr. Robot → Searlock → User |
| Legal + Code | User → Saul → Mr. Robot → Searlock → User |
| Deal analysis | User → NOVA → Searlock → User |
| Research | Parallel agents → Synthesize → Searlock → User |

---

## Tagline

> *"Every task goes through TASKS.md. Every artifact goes through Searlock. Every completion goes into memvid. No exceptions."*
