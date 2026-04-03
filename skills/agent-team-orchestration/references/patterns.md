# Workflow Patterns Reference

## Pattern 1: Spec → Build → Review

Classic production workflow.

```
User Request → Spec (Saul/Mr. Robot) → Build (Mr. Robot) → Review → Ship
```

**Steps:**
1. Orchestrator receives request
2. Spawn agent to create spec/plan
3. Spawn builder to execute plan
4. Spawn reviewer (or orchestrator reviews)
5. Ship or return for fixes

**Use when:** New feature, significant change, anything requiring planning

## Pattern 2: Parallel Research

Multiple agents research different aspects simultaneously.

```
                    ┌→ Agent A: Research X ─┐
User Request → Orchestrator → Agent B: Research Y ─→ Synthesize → Report
                    └→ Agent C: Research Z ─┘
```

**Steps:**
1. Break down research into independent tasks
2. Spawn multiple agents in parallel
3. Collect all outputs
4. Synthesize into unified report

**Use when:** Research questions with distinct domains, time pressure

## Pattern 3: Escalation

When agent hits limit, escalate to more capable agent.

```
Builder (qwen) → Blocked → Orchestrator → Escalate → kimi (reasoning)
```

**Escalation triggers:**
- Task complexity exceeds agent's confidence
- Agent needs approval for risky action
- Cross-domain coordination needed

## Pattern 4: Iterative Refinement

Build → Review → Fix loop until quality bar met.

```
Build → Review → Fixes → Review → Fixes → ... → Done
         ↑__________|
```

**Rules:**
- Max 3 iterations
- If still failing, escalate
- Document what changed each iteration

## Pattern 5: Fan-out/Fan-in

Distribute work, collect results.

```
            ┌→ Agent 1 ─→ Artifact 1 ─┐
Task → Split → Agent 2 ─→ Artifact 2 ─→ Merge → Final
            └→ Agent 3 ─→ Artifact 3 ─┘
```

**Use when:** Task can be parallelized (e.g., analyze multiple documents, test multiple features)

**Merge strategy:**
- Combine artifacts into unified output
- Cross-reference and resolve conflicts
- Single reviewer checks merged result

## Pattern 6: Handoff Chain

Pass through specialized agents in sequence.

```
Legal (Saul) → Technical (Mr. Robot) → Compliance (Saul) → Ship
```

**Each agent:**
- Works in their specialty
- Produces handoff message
- Next agent picks up from artifact

## Current Team Patterns

### Legal Analysis Workflow

```
User → Oculus → Saul (analyze) → Oculus → Review → User
```

### Coding Workflow

```
User → Oculus → Mr. Robot (build) → Review → Oculus → User
```

### Legal + Code Hybrid

```
User → Oculus → Saul (legal requirements) → Mr. Robot (implementation) → Saul (compliance check) → User
```

## Pattern Selection Guide

| Task Type | Pattern |
|-----------|---------|
| New feature | Spec → Build → Review |
| Quick fix | Build → Review |
| Research question | Parallel Research |
| Complex judgment | Escalation |
| Quality-critical | Iterative Refinement |
| Multi-file change | Fan-out/Fan-in |
| Cross-domain | Handoff Chain |

## Anti-Patterns (Avoid!)

| Anti-Pattern | Why Bad |
|--------------|---------|
| Endless iteration loops | Cap at 3 |
| Solo orchestrator doing everything | Delegate! |
| No handoff documentation | Next agent clueless |
| Skipping review | Quality drifts |
| Single agent for everything | Wrong specialist for task |