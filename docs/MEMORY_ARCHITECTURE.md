# OpenClaw Memory System Architecture

## 1. Problem Statement

### Current Pain Points

| Issue | Impact | Frequency |
|-------|--------|-----------|
| **Session Isolation** | Group chat sessions don't share context with main session | Always |
| **Context Compaction** | Old context dropped when tokens near limit | Every ~20 messages |
| **No Freshness Mechanism** | No way to know if workspace files changed | Until manual trigger |
| **Stale Agent Roster** | New agents (Linh/NOVA) invisible to group sessions | After agent creation |
| **Contradictory Responses** | Agent says X doesn't exist, then says X exists | When confused |

### Root Cause Analysis

```
OpenClaw Session Lifecycle:
┌─────────────────────────────────────────┐
│  Session Start                          │
│    ↓                                    │
│  Load workspace files (SOUL, USER, etc) │ ← ONCE only
│    ↓                                    │
│  Conversation continues...              │
│    ↓                                    │
│  Context compaction (tokens ≈ limit)    │ ← Old info dropped
│    ↓                                    │
│  Session ends / idle timeout            │
└─────────────────────────────────────────┘

Problem: After compaction, agent loses workspace state
         No mechanism to re-sync with source of truth
```

---

## 2. Session Types & Behaviors

### 2.1 Main Session (Direct Message)
- **Lifetime:** Persistent while active
- **Context Load:** Full workspace at start
- **Compaction:** Yes, but re-reads SOUL.md periodically
- **Memory Access:** Full access to MEMORY.md

### 2.2 Group Chat Session
- **Lifetime:** Per-message or short-lived
- **Context Load:** Minimal at start
- **Compaction:** Aggressive (group chats = noisy)
- **Memory Access:** Restricted (no personal MEMORY.md)

### 2.3 Sub-agent Session
- **Lifetime:** Task-bound (spawn → complete → die)
- **Context Load:** Agent-specific workspace only
- **Compaction:** Rare (short lifetime)
- **Memory Access:** Own workspace MEMORY.md only

---

## 3. Proposed Memory Architecture

### 3.1 Layered Memory Model

```
┌─────────────────────────────────────────────────────────┐
│  LAYER 4: Ephemeral Context                             │
│  - Current conversation                                   │
│  - Token budget: 80% of limit                             │
│  - Auto-compacted when full                               │
└─────────────────────────────────────────────────────────┘
                            ↓ Check if stale
┌─────────────────────────────────────────────────────────┐
│  LAYER 3: Working Memory (Workspace Files)              │
│  - SOUL.md, USER.md, AGENTS.md                          │
│  - Loaded at session start                                │
│  - ⚠️ CURRENTLY NOT REFRESHED after compaction          │
└─────────────────────────────────────────────────────────┘
                            ↓ Version check (proposed)
┌─────────────────────────────────────────────────────────┐
│  LAYER 2: State Snapshot (.state.json)                 │
│  - Version counter, timestamp                           │
│  - Agent roster, skill list                             │
│  - Small (< 1KB), cheap to read                         │
└─────────────────────────────────────────────────────────┘
                            ↓ Persistent storage
┌─────────────────────────────────────────────────────────┐
│  LAYER 1: Long-term Memory                              │
│  - MEMORY.md (main session only)                        │
│  - memory/YYYY-MM-DD.md (daily logs)                    │
│  - External: GitHub, databases                          │
└─────────────────────────────────────────────────────────┘
```

### 3.2 State Synchronization Protocol

**Current Flow (Broken):**
```
Message → Load context → Reply
              ↓
         [No re-sync with workspace]
```

**Proposed Flow (Fixed):**
```
Message → Check .state.json version
              ↓
    ┌───── Match? ─────┐
    ↓                   ↓
   Yes                  No
    ↓                   ↓
Use context      Re-read SOUL.md
                   + GROUP_INTRO.md
                        ↓
                      Update version
                        ↓
                      Reply
```

---

## 4. Implementation Specification

### 4.1 File: `.state.json`

**Location:** `~/.openclaw/workspace/.state.json`

**Schema:**
```json
{
  "version": 5,
  "lastUpdated": "2026-04-03T16:30:00+08:00",
  "agents": {
    "count": 5,
    "list": ["oculus", "saul", "coder", "searlock", "nova"]
  },
  "skills": {
    "count": 11,
    "lastInstalled": "self-improving-agent"
  },
  "checksums": {
    "SOUL.md": "a3f5d2...",
    "GROUP_INTRO.md": "b8e1c4..."
  }
}
```

**Update Triggers:**
- New agent created → version++
- Agent renamed/deleted → version++
- Skill installed/removed → version++
- SOUL.md edited → version++

### 4.2 Modified SOUL.md Header

Add to top of SOUL.md:

```markdown
## ⚠️ CRITICAL: Context Freshness Protocol

**Before EVERY response:**

1. Read `.state.json` → check `version`
2. Compare with your current context version
3. If different → RE-READ: SOUL.md, GROUP_INTRO.md
4. Update your internal version tracker

**Why:** Group chat sessions suffer from aggressive context compaction.
Your view of the system may be outdated by 10s of messages.

**Token cost:** ~50 tokens to check version vs ~500+ to guess wrong.
```

### 4.3 Critical Operation Rules

**For System Introduction:**
```
Trigger words: "introduce", "giới thiệu", "team", "system", "agents"

Actions (in order):
1. MUST read `.state.json`
2. MUST read `openclaw.json` → agents.list[]
3. MUST update `GROUP_INTRO.md` with current roster
4. MUST verify before stating existence of any agent
5. Reply using updated GROUP_INTRO.md only

Forbidden: "Let me check..." → guess → contradict yourself
Required: Check → verify → confident statement
```

**For Agent Spawning:**
```
Before spawning any agent:
1. Verify agent exists in .state.json
2. Verify workspace folder exists
3. If unsure → delegate to main orchestrator (Oculus DM)

Never spawn "Linh" when system has "Searlock"
```

### 4.4 Cost Analysis

| Strategy | Tokens/Message | Accuracy | Implementation |
|----------|---------------|----------|----------------|
| Current (no refresh) | 0 | Low | ✗ Stale |
| Full re-read | 500-1000 | High | ✗ Expensive |
| **Version check** | **~50** | **High** | **✓ Proposed** |
| Triggered refresh | 0-500 | Medium | Partial |

---

## 5. Migration Path

### Phase 1: Immediate (Now)
- [ ] Create `.state.json` with current state
- [ ] Update SOUL.md with freshness protocol
- [ ] Add GROUP_INTRO.md template

### Phase 2: Validation (Next)
- [ ] Test group chat intro with stale session
- [ ] Verify version check catches changes
- [ ] Document token savings

### Phase 3: Automation (Future)
- [ ] Hook into agent creation to auto-bump version
- [ ] Consider shared memory layer (Redis/file)
- [ ] Optimize for multi-session consistency

---

## 6. Source of Truth Hierarchy

**When conflicting information:**

1. **`.state.json`** — version & checksums
2. **`openclaw.json`** — agent roster, config
3. **Workspace files** — SOUL.md, GROUP_INTRO.md
4. **Session context** — current conversation
5. **MEMORY.md** — long-term curated (main session only)

**Rule:** Lower number wins. If 1 contradicts 4, trust 1.

---

## 7. Anti-Patterns to Avoid

### ❌ Don't: Trust Session Context for Facts
```
User: "List all agents"
Agent: "Saul and Mr. Robot"  ← WRONG (missing Searlock, NOVA)
Reason: Context from 50 messages ago
```

### ✅ Do: Verify Before Stating
```
User: "List all agents"
Agent: [reads .state.json] → "Oculus, Saul, Mr. Robot, Searlock, NOVA"
```

### ❌ Don't: Contradict Yourself
```
"Linh doesn't exist... wait, Linh does exist!"
Reason: Confused between old and new context
```

### ✅ Do: Stop and Re-read
```
"My context may be stale. Let me verify the current roster..."
```

---

## 8. Summary

**The Goal:** Zero stale context in group chats

**The Method:** Versioned state file + mandatory freshness check

**The Cost:** ~50 tokens per message (vs 0 now, 500+ naive)

**The Win:** Accurate, confident, non-contradictory responses

---

_This document serves as the single source of truth for OpenClaw memory architecture._
