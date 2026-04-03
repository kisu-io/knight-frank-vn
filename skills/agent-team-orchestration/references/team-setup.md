# Team Setup Reference

## Agent Roles

Every agent has one primary role. Overlap causes confusion.

| Role | Purpose | Model Guidance |
|------|---------|----------------|
| **Orchestrator** | Route work, track state, make priority calls | High-reasoning (handles judgment) |
| **Builder** | Produce artifacts — code, docs, configs | Cost-effective for mechanical work |
| **Reviewer** | Verify quality, push back on gaps | High-reasoning (catches what builders miss) |
| **Ops** | Cron jobs, standups, health checks, dispatching | Cheapest reliable model |

## Keezhu's Current Team

### Oculus (Orchestrator)
- **Agent ID:** `oculus` (default)
- **Model:** minimax-m2.5:cloud
- **Workspace:** `/home/saul-ai/.openclaw/workspace`
- **Role:** Universal task handling, sub-agent routing, memory management

### Saul (Legal Builder)
- **Agent ID:** `saul`
- **Model:** qwen3.5:cloud
- **Workspace:** `/home/saul-ai/.openclaw/workspace-agents/saul/`
- **Specialty:** Vietnamese land law, investment projects, land disputes
- **Personality:** Saul Goodman — clever, unconventional, gets results

### Mr. Robot / coder (Coding Builder)
- **Agent ID:** `coder`
- **Model:** kimi-k2.5:cloud
- **Workspace:** `/home/saul-ai/.openclaw/workspace-agents/coder/`
- **Specialty:** Code generation, debugging, refactoring, system optimization
- **Personality:** Calm hacker at 2 a.m., dry wit, perfectionist
- **Vision:** Yes — can read code screenshots and error logs

## Workspace Structure

```
~/.openclaw/
├── openclaw.json              # Agent registry
├── workspace/                 # Oculus (main)
│   ├── MEMORY.md
│   ├── SOUL.md
│   ├── USER.md
│   └── skills/
│       └── agent-team-orchestration/
└── workspace-agents/          # Sub-agents
    ├── saul/
    │   ├── SKILL.md
    │   ├── MEMORY.md
    │   └── memory/
    └── coder/
        ├── SKILL.md
        ├── MEMORY.md
        └── memory/
```

## Model Capabilities

| Model | Reasoning | Vision | Best For |
|-------|-----------|--------|----------|
| minimax-m2.7:cloud | Yes | No | Orchestrator, judgment calls |
| qwen3.5:cloud | Yes | Yes | Builders, legal analysis |
| kimi-k2.5:cloud | Yes | Yes | Builders, code, review |

## Adding a Reviewer Agent

To add dedicated reviewer (optional):

1. Create workspace: `workspace-agents/reviewer/`
2. Add SKILL.md with reviewer persona
3. Add to `openclaw.json` agents.list
4. Spawn when cross-checking critical work

**Alternative:** Use existing agents with reviewer prompt:
```
You are now in REVIEWER mode. Check this artifact for:
- Correctness
- Edge cases
- Match to spec
- Hidden risks
```
