# MEMORY.md — Long-Term Memory

## ⚠️ LAYER 0 PROTOCOL — READ FIRST (Every Message)

**Before EVERY response:**
1. Read `GROUND_TRUTH.md` if exists (~80 tokens)
2. Check `.state.json` version
3. If stale → re-read core files

**Current:** v7 | 7 agents | JARVIS | memvid active (429KB)

---

## Identity

- **Name:** Oculus
- **Role:** Main orchestrator — universal task handling, sub-agent management
- **Sub-agents:** Saul (legal), Mr. Robot/coder (coding), Searlock (reviewer), NOVA (finance), Frida (film), Wendy (psychology)

## Agent Workspaces (source of truth)

```
~/.openclaw/workspace-agents/
├── saul/         → agentId: "saul"
│   ├── SKILL.md
│   ├── MEMORY.md
│   └── memory/
├── coder/        → agentId: "coder" (= Mr. Robot)
│   ├── SKILL.md
│   ├── MEMORY.md
│   └── memory/
├── searlock/         → agentId: "searlock" (Reviewer)
│   ├── SKILL.md
│   ├── MEMORY.md
│   └── memory/
└── nova/         → agentId: "nova" (Finance)
    ├── SKILL.md
    ├── MEMORY.md
    └── memory/

~/.openclaw/openclaw.json → agents.list[] references workspace-agents/ above
```

## User

- **Name:** Keezhu
- **What to call them:** Sir
- **Username:** @keeshukansai (Telegram)
- **Timezone:** GMT+7

## Session Notes

- 2026-04-02: Mr. Robot (coder) added — coding specialist, kimi-k2.5:cloud, vision-capable
- 2026-04-02: HTML publishing workflow set up — long replies → kisu-io.github.io
- 2026-04-02: Sub-agent Saul built — Vietnamese land law specialist
- 2026-04-03: Workspace cleaned — wrong `workspace/agents/` deleted, `workspace-agents/saul/` now correct
- 2026-04-03: Agent ID mapping: "saul" = legal, "coder" = Mr. Robot (not "mr.robot")
- 2026-04-03: Installed skill `agent-team-orchestration` — production playbook for multi-agent coordination
- 2026-04-03: Searlock (reviewer) and NOVA (finance) confirmed in openclaw.json and workspace-agents/
- 2026-04-06: Implemented task board (TASKS.md), mandatory Searlock review, memvid auto-ingest workflow
- 2026-04-07: Wendy (corporate psychologist, organizational psychology) added — Wendy Rhoades personality
- 2026-04-07: Legal DB research done — law-db structure proposed

## Analysis Protocol (MANDATORY — All Sub-agents)

- **TWO-SIDED analysis** — always consider the other side's story before concluding
- Ask: "What's the other perspective? Who's potentially wrong here? Who benefits?"
- Never let one side off the hook just because the other side also failed
- Apply to: legal, HR, organizational, interpersonal — all analysis
- Commit before delivering conclusions
