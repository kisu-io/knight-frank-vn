# Learnings

Corrections, insights, and knowledge gaps captured during development.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## Entry: $(date +%Y-%m-%d)

**Category:** `correction`  
**Pattern-Key:** `subagent-timeout-gateway-sighandler`

### Situation
Subagent spawned via `sessions_spawn` with `runtime=subagent` times out after ~15s even when task should take longer (e.g., research + writing task).

### Root Cause
Two issues identified:
1. **Default timeout too short** — subagent had `timeoutSeconds: 120` in config but only ran 15s before being killed. Possible SIGTERM from gateway restart or misconfigured agent timeout.
2. **Subagent env isolation** — `GITHUB_TOKEN` env var not passed to subagent workspace. Token stored at `~/.openclaw/.gh_token` but subagent workspace at `~/.openclaw/workspace-agents/[name]/.gh_token` wasn't being read.

### Fix Applied
- Store token at `~/.openclaw/workspace-agents/[agent]/.gh_token` per agent workspace
- Pass `env: { GITHUB_TOKEN: "..." }` when spawning subagents via `sessions_spawn`
- For quick tasks, Oculus handles directly rather than spawning subagent

### Lesson Learned
Subagent workspace isolation means shared config tokens aren't automatically available. Always pass sensitive env vars explicitly when spawning.

**See Also:** `subagent-timeout`
