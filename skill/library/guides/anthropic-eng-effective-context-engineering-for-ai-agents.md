---
title: "Effective context engineering for AI agents"
url: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
fetch_url: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
publisher: "Anthropic"
published: "Sep 29, 2025"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Decide how much background, which files and how many examples go into a prompt, and plan tasks that will outlast one context window"
---
# Effective context engineering for AI agents

**Use when:** deciding how much background, which files and how many examples go into a prompt, and planning tasks that will outlast one context window

## Rules
- Aim for the smallest set of high-signal text that still produces the wanted result. Recall of any one detail drops as context grows, on every model. [Why context engineering is important; The anatomy of effective context]
- Do not read "minimal" as "short". Give all the information the agent needs up front to behave as intended, and cut what does not change behavior. [The anatomy of effective context]
- Pitch instructions between two failures: brittle if-then logic that scripts every move, and vague guidance that gives no concrete signal. [The anatomy of effective context]
- Check the draft for assumed shared context. If the reader would need to have been in the room, write the missing fact down. [The anatomy of effective context]
- Split a longer prompt into labeled sections, such as background, instructions, tool guidance and output description, using XML tags or Markdown headers. The exact format matters less as models improve. [The anatomy of effective context]
- Start with a minimal prompt on the best model available, see how it fails, then add an instruction or example for each failure seen. [The anatomy of effective context]
- Use a few varied, typical examples to show the behavior. Do not paste a long list of edge cases to cover every rule. [The anatomy of effective context]
- When several tools could do the job, say which to use. If a person could not say for certain which tool fits, the agent will not do better. [The anatomy of effective context]
- Point to material instead of pasting it: give file paths, saved queries or links and let the agent open them when needed. [Context retrieval and agentic search]
- Mix both approaches: put the few things that always matter in the prompt and leave the rest for the agent to find. The post suggests this mix may suit less changeable material such as legal or finance work. [Context retrieval and agentic search]
- When the agent must explore, tell it where to look and how to search. Without guidance it can chase dead ends and waste context. [Context retrieval and agentic search]
- For large data, ask for targeted queries and partial reads rather than loading whole files. [Context retrieval and agentic search]
- For work across many steps with clear milestones, ask the agent to keep a notes file outside the conversation with progress, decisions and dependencies. [Structured note-taking]
- When asking for a summary to carry work forward, name what must survive: design decisions, unresolved bugs and implementation details. Drop repeated tool output. [Compaction]
- When writing such a summary prompt, first make sure nothing important is lost, then trim. [Compaction]
- Use subagents for complex research where parallel exploration pays off. Ask each for a condensed summary, often 1,000 to 2,000 tokens, not its raw findings. [Sub-agent architectures]

## Watch out
- Advice on compaction and tool sets is aimed at people building agents. In Claude Code, compaction happens for you, and CLAUDE.md is loaded up front while files are found with search tools. [Context retrieval; Compaction]
- Exploring at run time is slower than supplying the data. Supply it when you already know exactly what is needed. [Context retrieval and agentic search]
- The post expects smarter models to need less prescriptive prompts, so treat heavy scaffolding as something to test and remove. [Conclusion]
