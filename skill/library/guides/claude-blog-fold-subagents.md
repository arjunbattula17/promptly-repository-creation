---
title: "Building agents: When to fold subagents into your main agent loop"
url: https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop
fetch_url: https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop
publisher: "Anthropic"
published: "2026-10-22"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Decide whether a draft should ask for subagents or a multi-agent design, or whether one agent with skills and tools is enough"
---
# Building agents: When to fold subagents into your main agent loop

**Use when:** deciding whether a prompt should ask for subagents or a multi-agent design, or whether one agent with skills and tools is enough.

## Rules
- Default to one agent that writes its plan in context and revises it as results arrive. The planner should also be the one doing the work. [How to fold subagents]
- Ask for subagents only when context bloat measurably hurts one loop, when several tasks can run in parallel in throwaway contexts, or when one agent has tool-choice trouble or conflicting instructions. [Introduction]
- Do not copy an org chart or a list of job titles into a set of agents. [Introduction]
- When you do split, split by context: give each subagent work that needs little from the rest and returns a compact result. Good fits are independent research paths, components with clean interfaces and black-box checks. [Progressive disclosure]
- Do not split by type of problem. Each handoff loses detail. [Progressive disclosure]
- Drop routing steps, fixed reasoning pipelines and plan rewriters from a design unless a test shows they help. Their usual feedback on such designs is that a clear system prompt, a handful of simple data tools (4 to 5) and strict checks on the output are enough for most of the need. [Introduction]
- Put team procedure in skills, reference facts behind a lookup, and hard limits (validation, approval) in tools or code rather than in prompt wording. [How several teams can contribute]
- Before changing an agent design, ask for a small end-to-end test set (10 good examples is enough to start) that covers every chain and every rule that must not break. [Task-completion evals]
- Compare which individual tasks changed result, not only the total score, and run each task more than once. Their own regression appeared in one run of two. [Folding subagents via skills and tools]
- Change one thing at a time, and keep a subagent only if the folded version scores worse. [Closing]

## Watch out
- Written for teams building agents on Claude Platform, not for ordinary Claude Code prompts. The splitting rules carry over, the migration steps do not.
- Subagents are still recommended for verification, parallel work and separating permissions.
- The evidence is comparisons across several enterprise deployments, with one customer seeing roughly 2x faster runtime. No full dataset is published.
- Tool choice tends to degrade past 30 to 50 tool definitions in the system prompt.
