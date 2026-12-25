---
title: "Create custom subagents"
url: https://code.claude.com/docs/en/sub-agents
fetch_url: https://code.claude.com/docs/en/sub-agents.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Decide whether a draft needs a helper agent, and write the delegation or the agent file so it stands on its own"
---
# Create custom subagents

**Use when:** the draft asks for parallel work, a helper or reviewer agent, or a custom agent file, or when the finished prompt will be passed on to a subagent.

## Rules
- Keep the work in the main conversation when it needs back-and-forth, when phases share a lot of context, when it is a quick targeted change, or when speed matters. [Choose between subagents and main conversation]
- Ask for a subagent when the work is self-contained and returns a summary, produces long output nobody needs later, or needs tighter tool limits. [Choose between subagents and main conversation]
- Write a delegation so it stands on its own. A normal subagent does not see the conversation, files already read or skills already used. Give paths, facts, constraints and the expected report. [What loads at startup]
- If the helper needs the whole conversation, ask for a fork or use `/subtask <task>`. A fork inherits everything so far. [Fork the current conversation]
- Restate any project rule that a search or planning helper must obey. The built-in Explore and Plan agents start without CLAUDE.md. Most other subagents do load it, so its rules need no repeating there. [What loads at startup]
- State the wanted format and length in the delegation. The session's output style does not reach a subagent, except in a fork. [What loads at startup]
- Say what to return and nothing else, such as only the failing tests with their errors. Many detailed reports fill the main context. [Isolate high-volume operations; Run parallel research]
- For parallel research, name the separate areas and make sure they do not depend on each other. For dependent steps, name the order and which agent does each. [Run parallel research; Chain subagents]
- To make a particular agent run, use an @-mention. Naming it in plain words usually works but leaves the choice to Claude. [Invoke subagents explicitly]
- Describe a new agent by its one job, when to use it, whether it is read-only, which model, and where to save the file. [Quickstart: create your first subagent; Example subagents]
- In an agent file, write the `description` as when to delegate, specific enough to single out that agent. Add wording such as "use proactively" only if it should start on its own. [Understand automatic delegation; Example subagents]
- Write the agent's body as a full system prompt: role, steps when invoked, what to check, and how to report. It replaces the Claude Code system prompt for that agent. [Write subagent files; Example subagents]
- Limit capability with the `tools` field, not with a sentence. An agent that keeps Bash can still change files. [Restrict which tools a subagent can use]
- For more work on the same subject, ask Claude to resume that subagent so it keeps its history. A new call starts fresh. Use a general-purpose or custom agent for this, because Explore and Plan may not be resumable. [Resume subagents]

## Watch out
- Subagents cannot ask the user questions: `AskUserQuestion` is removed. Settle open choices before delegating. [Available tools]
- Subagents started from the main conversation run in the background by default. In interactive terminal, VS Code and desktop sessions on the user's machine, asking Claude to wait has no effect while fork mode is on, which is the default. [Run subagents in foreground or background]
- Each subagent uses its own tokens and counts toward the same usage limits. [introduction]
- A subagent cannot start a workflow, and nesting stops three layers below the main conversation by default. [Available tools; Let subagents spawn their own subagents]
- Keep descriptions short. Claude Code warns when custom agents' descriptions together pass 15,000 tokens. [introduction]
