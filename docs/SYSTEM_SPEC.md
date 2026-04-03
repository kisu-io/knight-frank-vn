# Oculus Agent System — Current State Specification

**Date:** 2026-04-03  
**Version:** 1.0  
**Purpose:** Technical specification for memory architecture implementation

---

## 1. System Overview

Oculus is a multi-agent orchestration system built on OpenClaw. It consists of 1 main orchestrator and 4 specialized sub-agents, all running Ollama cloud models.

**Current Pain Point:** Context staleness in group chat sessions — agents lose sync with workspace state after context compaction.

---

## 2. Agent Roster

| Agent ID | Name | Role | Model | Workspace |
|----------|------|------|-------|-----------|
| `oculus` | Oculus | Main Orchestrator | `ollama/minimax-m2.7:cloud` | `~/.openclaw/workspace/` |
| `saul` | Saul | Legal Specialist | `ollama/qwen3.5:cloud` | `~/.openclaw/workspace-agents/saul/` |
| `coder` | Mr. Robot | Coding Specialist | `ollama/kimi-k2.5:cloud` | `~/.openclaw/workspace-agents/coder/` |
| `searlock` | Searlock | Reviewer | `ollama/kimi-k2.5:cloud` | `~/.openclaw/workspace-agents/searlock/` |
| `nova` | NOVA | Financial Analyst | `ollama/qwen3.5:cloud` | `~/.openclaw/workspace-agents/nova/` |

**Model Aliases:** minimax, kimi, qwen, glm, heartbeat

---

## 3. Session Architecture

### 3.1 Session Types

```
┌─────────────────────────────────────────────────────────────┐
│  MAIN SESSION (DM with Keezhu)                               │
│  • Channel: telegram:566009262                              │
│  • Lifetime: Persistent while active                        │
│  • Context Load: Full workspace files at start                │
│  • Compaction: Yes, but re-reads SOUL.md periodically         │
│  • Memory Access: Full (SOUL, USER, MEMORY, AGENTS)         │
│  • Works well ✓                                             │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  GROUP CHAT SESSION                                          │
│  • Channel: telegram group (ID unknown)                     │
│  • Lifetime: Per-message or short-lived                     │
│  • Context Load: Minimal, aggressive compaction             │
│  • Compaction: Very aggressive (group noise)                │
│  • Memory Access: Restricted (no personal MEMORY.md)        │
│  • PROBLEM: Stale context, missing agents, contradictions   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  SUB-AGENT SESSION                                           │
│  • Spawned via: sessions_spawn with agentId                 │
│  • Lifetime: Task-bound (spawn → complete → die)            │
│  • Context Load: Agent-specific workspace only              │
│  • Compaction: Rare (short lifetime)                        │
│  • Memory Access: Own workspace MEMORY.md only              │
│  • Works well ✓ (with timeout fixes)                      │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 The Problem: Context Compaction

**What happens:**
1. Group chat session starts
2. Loads minimal context (last N messages)
3. Agent thinks there are only 2 agents (saul, coder)
4. Context compacts, old info dropped
5. Keezhu asks "introduce the system"
6. Agent guesses → "Linh doesn't exist... wait, actually Linh exists"
7. Contradictory response

**Why it happens:**
- No mechanism to re-sync with workspace after compaction
- `SOUL.md` only read at session start
- `openclaw.json` agents.list never checked during session

---

## 4. File Structure

```
~/.openclaw/
├── openclaw.json              # Config: agents, models, channels
├── workspace/
│   ├── SOUL.md               # JARVIS persona, CRITICAL rules
│   ├── USER.md               # User preferences (timezone, style)
│   ├── AGENTS.md             # Session startup rules
│   ├── MEMORY.md             # Long-term memory (main session only)
│   ├── GROUP_INTRO.md        # Group chat intro template
│   ├── HEARTBEAT.md          # Periodic tasks
│   ├── TOOLS.md              # Tool preferences
│   ├── .state.json           # NEW: Versioned state file
│   ├── memory/
│   │   └── 2026-04-02.md     # Daily logs
│   ├── skills/
│   │   ├── agent-team-orchestration/
│   │   ├── humanizer/
│   │   ├── marketing-skills/
│   │   ├── ocr/
│   │   ├── prompt-engineering-expert/
│   │   ├── self-improving-agent/
│   │   ├── skill-vetter/
│   │   ├── table-image/
│   │   ├── telegram-ascii-table/
│   │   └── vietnamese/
│   ├── tools/
│   │   ├── publish-html.sh
│   │   ├── table-image.py
│   │   └── telegram-ascii-table.py
│   └── docs/
│       └── MEMORY_ARCHITECTURE.md
│
└── workspace-agents/
    ├── saul/
    │   ├── SKILL.md
    │   └── MEMORY.md
    ├── coder/
    │   ├── SKILL.md
    │   └── MEMORY.md
    ├── searlock/
    │   ├── SKILL.md
    │   └── MEMORY.md
    └── nova/
        ├── SKILL.md
        └── MEMORY.md
```

---

## 5. Configuration (openclaw.json)

```json
{
  "agents": {
    "defaults": {
      "workspace": "/home/saul-ai/.openclaw/workspace",
      "timeoutSeconds": 120,
      "model": {
        "primary": "ollama/minimax-m2.7:cloud",
        "fallbacks": [
          "ollama/kimi-k2.5:cloud",
          "ollama/glm-5:cloud",
          "ollama/qwen3.5:cloud"
        ]
      },
      "models": {
        "ollama/minimax-m2.7:cloud": { "alias": "minimax" },
        "ollama/kimi-k2.5:cloud": { "alias": "kimi" },
        "ollama/glm-5:cloud": { "alias": "glm" },
        "ollama/qwen3.5:cloud": { "alias": "qwen" },
        "ollama/ministral-3:cloud": { "alias": "heartbeat" }
      }
    },
    "list": [
      { "id": "oculus", "default": true, "workspace": "/home/saul-ai/.openclaw/workspace" },
      { "id": "saul", "workspace": "/home/saul-ai/.openclaw/workspace-agents/saul", "model": "ollama/qwen3.5:cloud" },
      { "id": "coder", "workspace": "/home/saul-ai/.openclaw/workspace-agents/coder", "model": "ollama/kimi-k2.5:cloud" },
      { "id": "searlock", "workspace": "/home/saul-ai/.openclaw/workspace-agents/searlock", "model": "ollama/kimi-k2.5:cloud" },
      { "id": "nova", "workspace": "/home/saul-ai/.openclaw/workspace-agents/nova", "model": "ollama/qwen3.5:cloud" }
    ]
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "groupPolicy": "open",
      "groups": { "*": { "requireMention": true } },
      "execApprovals": { "enabled": true }
    }
  }
}
```

---

## 6. Current State File (.state.json)

```json
{
  "version": 1,
  "lastUpdated": "2026-04-03T16:30:00+08:00",
  "agents": {
    "count": 5,
    "list": ["oculus", "saul", "coder", "searlock", "nova"],
    "models": {
      "oculus": "ollama/minimax-m2.7:cloud",
      "saul": "ollama/qwen3.5:cloud",
      "coder": "ollama/kimi-k2.5:cloud",
      "searlock": "ollama/kimi-k2.5:cloud",
      "nova": "ollama/qwen3.5:cloud"
    }
  },
  "skills": {
    "count": 11,
    "list": [
      "agent-team-orchestration",
      "humanizer",
      "marketing-skills",
      "ocr",
      "prompt-engineering-expert",
      "self-improving-agent",
      "skill-vetter",
      "table-image",
      "telegram-ascii-table",
      "vietnamese"
    ],
    "lastInstalled": "telegram-ascii-table"
  },
  "orchestrator": {
    "name": "Oculus",
    "persona": "JARVIS",
    "primaryModel": "ollama/minimax-m2.7:cloud"
  }
}
```

---

## 7. Pain Points Summary

| # | Issue | Impact | Current Workaround |
|---|-------|--------|-------------------|
| 1 | Group chat agent roster stale | Wrong intro, contradictions | Manual re-read (not automatic) |
| 2 | Context compaction drops workspace info | Loses agent/skill knowledge | SOUL.md re-read (but not enforced) |
| 3 | No version check mechanism | Can't detect stale context | None |
| 4 | Session isolation between DM and group | DM knows more than group | None |
| 5 | Contradictory responses | "X doesn't exist... wait X exists" | Manual correction |

---

## 8. Requirements for Memory Architecture

### 8.1 Functional Requirements

**FR1: Freshness Guarantee**
- Agent must detect when context is stale
- Must re-read source of truth before critical operations
- Critical operations: system intro, agent spawning, config queries

**FR2: Token Efficiency**
- Solution must not exceed ~100 tokens per message for freshness check
- Full re-read should only happen when version mismatch detected

**FR3: Multi-Session Consistency**
- DM, group, and sub-agent sessions should have consistent agent roster view
- Changes to agents must propagate to all sessions within 1 message

**FR4: Automatic Recovery**
- Agent should recover from stale context without user intervention
- Should not require "please re-read" commands

### 8.2 Non-Functional Requirements

**NFR1: Speed**
- Freshness check < 100ms
- Re-read operation < 500ms

**NFR2: Reliability**
- 99.9% accuracy in detecting stale context
- Zero false positives (claiming fresh when stale)

**NFR3: Maintainability**
- State updates must be automatic (agent creation, renaming, deletion)
- No manual editing of `.state.json`

---

## 9. Success Criteria

Test scenario: Group chat asks "introduce the system" after new agent added

**Before:**
```
User: "introduce the system"
Agent: "We have Saul and Mr. Robot... wait, actually there's also Linh..."
        ↑ Contradictory, confused
```

**After:**
```
User: "introduce the system"
Agent: [checks .state.json version]
Agent: [re-reads if needed]
Agent: "Oculus orchestrates: Saul (legal), Mr. Robot (coding), Searlock (reviewer), NOVA (finance)."
        ↑ Confident, accurate, consistent
```

---

## 10. Open Questions

1. Should `.state.json` be auto-generated from `openclaw.json` on every config change?
2. How to handle checksums for large files (should we hash or just version)?
3. Should we implement session-level caching (Redis/memory) or stick to file-based?
4. What is the exact token cost of reading `.state.json` vs full re-read?

---

**Document Status:** Ready for implementation  
**Next Step:** Build memory architecture with version checking protocol
