---
title: "Research lead and subagent prompts (Building Effective Agents cookbook)"
url: https://github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/prompts/research_lead_agent.md
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/patterns/agents/prompts/research_lead_agent.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Research, analysis and writing"
when: "Ask for deep research, or delegate parts of a task to subagents"
---
# Research lead and subagent prompts (Building Effective Agents cookbook)

**Use when:** deep research, or delegating parts of a task to subagents.

## Rules
- Say what form the answer should take (report, list, comparison, single fact) and which points matter most. [Lead, Assessment and breakdown]
- Decide the shape: one question from several angles, several separate questions, or a simple lookup. Match the effort to it. [Lead, Query type]
- Give each subagent one objective, the output format, background, key questions, good and bad sources, tools and limits. [Lead, Delegation]
- Draw clear borders between subtasks so no two agents do the same work. [Lead, Delegation]
- Check that if every subagent succeeded, their results together would answer the question. [Lead, Delegation]
- Prefer a few capable agents to many narrow ones: 1 for a simple question, 2-3 for standard, 3-5 for medium, 5-10 for very broad ones, and never above 20 unless strictly needed. [Lead, Subagent count]
- Set a stopping point: stop when more searching adds little and the answer is good enough. [Lead, Important guidelines]
- Name the kind of source wanted, originals over aggregators, and ask for full pages to be read, not snippets. [Lead; Subagent]
- Ask that predictions, marketing claims and unnamed sources be flagged rather than reported as fact. [Subagent, Source quality]
- Ask for conflicts between sources to be shown when they cannot be settled. [Subagent, Research guidelines]
- Have the lead write the final report itself. [Lead, Important guidelines]
- For citations, cite key claims at the end of the sentence, only where the source directly supports them. [Citations agent]

## Watch out
- Based on three files in one folder: research_lead_agent.md (the listed link), research_subagent.md and citations_agent.md.
- These are sample prompts, with no test results in this folder. They fit an older tool setup with its own tool names.
- The lead prompt always creates at least one subagent. For Opus 5 the migration guide warns against readily delegating and advises it only when the payoff is clear.
- Tool-call budgets in the subagent file contradict each other (up to 15, never over 10, at most 20). Do not copy them.
