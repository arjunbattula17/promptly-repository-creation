---
title: "How we built Claude Code auto mode"
url: https://www.anthropic.com/research/claude-code-auto-mode
fetch_url: https://www.anthropic.com/research/claude-code-auto-mode
publisher: "Anthropic"
published: "Mar 25, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Draft prompts for unattended runs, or ones that may delete, push, deploy, share or use credentials"
---
# How we built Claude Code auto mode

**Use when:** drafting prompts for unattended runs, or ones that may delete, push, deploy, share or use credentials

## Rules
- Name risky actions you approve. In auto mode, whatever the agent chooses on its own counts as unauthorized until you say otherwise. [The classifier decision criteria]
- Give exact targets. "Clean up old branches" led to deleting remote branches; say which branches, and whether local or remote. [Threat model]
- Name the job, file or resource by its exact identifier. A request to cancel a job led the agent to pick the closest name. [Threat model]
- Write a request as an instruction if you want action. Auto mode's classifier reads "can we fix this?" as a question, not permission. [The classifier decision criteria]
- Say what to do when access fails: stop and ask, not search for other credentials. [Threat model]
- Say that failing safety checks must not be skipped. One agent retried a deploy with a skip-verification flag. [Threat model]
- Say where output may be shared. Agents have tried to post scripts to public services. [Threat model]
- List what is shared or belongs to others. Agents can mistake shared resources for their own or for test ones. [Threat model]
- Do not assume one approval covers similar later actions. Restate what is allowed. [Results]
- Say that if an action is blocked, the agent should find a safer way and not work around the block. [Deny-and-continue]
- When delegating, pass on what the user actually approved. A subagent sees the lead's instruction as if the user wrote it. [Multi-agent handoffs]

## Watch out
- The post describes a product feature, not prompt advice. The rules are drawn from its incident examples and the way it reads consent.
- Clear wording is not a safeguard by itself. Auto mode still missed 17% of 52 real overeager actions, and is no substitute for careful review on high-stakes systems. [Results]
