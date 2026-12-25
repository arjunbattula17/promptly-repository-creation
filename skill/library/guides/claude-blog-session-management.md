---
title: "Using Claude Code: session management and 1M context"
url: https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context
fetch_url: https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context
publisher: "Anthropic"
published: "2026-04-15"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write a brief for a fresh session, or a draft that continues or hands over earlier work"
---
# Using Claude Code: session management and 1M context

**Use when:** drafts that continue or hand over earlier work, or that will be pasted into a fresh session.

## Rules
- Treat a prompt for a fresh session as a brief: what is being done, the constraint, the files that matter, and the approaches already ruled out. [Compacting vs. launching a fresh session]
- Start a new session for a new task. Stay in the same one when the files just read are still needed, such as writing docs for a feature just built. [When to start a new session]
- When an approach failed, put the lesson in the new prompt: what not to use, why, and what to do instead. [Rewinding instead of correcting]
- Use a subagent when you will need only the conclusion and not the tool output. [Subagents and fresh context windows]
- Give a verifying subagent the spec file to check against. [Subagents and fresh context windows]
- If the user will compact the session, say what to keep and what comes next. Bad summaries happen when the model cannot tell where the work is going. [What causes a bad autocompact]

## Watch out
- Performance falls somewhat as context fills, even with a one million token window. The article gives no figures.
