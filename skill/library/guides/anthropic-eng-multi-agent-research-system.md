---
title: "How we built our multi-agent research system"
url: https://www.anthropic.com/research/multi-agent-research-system
fetch_url: https://www.anthropic.com/research/multi-agent-research-system
publisher: "Anthropic"
published: "Jun 13, 2025"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Research, analysis and writing"
when: "Draft research prompts, prompts that delegate to subagents, or a rubric for judging free-form reports"
---
# How we built our multi-agent research system

**Use when:** drafting research prompts, prompts that delegate to subagents, or a rubric for judging free-form reports

## Rules
- Use parallel agents for breadth-first questions with several independent directions. Avoid them when every agent needs the same context or the parts depend on each other. [Benefits of a multi-agent system]
- Give every subagent four things: an objective, an output format, guidance on tools and sources, and clear task boundaries. [Prompt engineering and evaluations]
- Never delegate with a short topic line alone. One-line briefs led subagents to repeat the same searches and leave gaps. [Prompt engineering and evaluations]
- State how much effort fits the question. The team's scale: simple fact-finding, 1 agent with 3 to 10 tool calls; a direct comparison, 2 to 4 subagents with 10 to 15 calls each; complex research, more than 10 subagents with divided duties. [Prompt engineering and evaluations]
- Tell the agent when to stop. Early versions kept searching after they had enough, or hunted for sources that did not exist. [Prompt engineering and evaluations]
- Ask for short, broad queries first, then a look at what exists, then narrower ones. Agents tend to start with long, specific queries that return little. [Prompt engineering and evaluations]
- Name where the answer lives. An agent searching the web for something held only in Slack cannot succeed. [Prompt engineering and evaluations]
- Set source quality rules, such as preferring primary sources. Human testers caught early agents choosing content farms over academic PDFs and personal blogs. [Effective evaluation of agents]
- Ask the lead agent to plan first: which tools fit, how complex the question is, how many subagents, and each one's role. [Prompt engineering and evaluations]
- Ask subagents to judge each result after it arrives, name the gaps and adjust the next query. [Prompt engineering and evaluations]
- Teach good working habits rather than fixed steps: split hard questions, weigh source quality, change approach on new facts, choose depth or breadth. [Prompt engineering and evaluations]
- Add explicit guardrails so agents do not spiral out of control. [Prompt engineering and evaluations]
- For large outputs such as code, reports or charts, have subagents save files and pass back a reference. This avoids losses when a coordinator retells the result. [Appendix]
- On long jobs, have the plan and finished phases written to a file before moving on, so they survive a context limit. [Architecture overview; Appendix]
- When a prompt fails, give Claude the prompt and the failure and ask it to diagnose and suggest a fix. [Prompt engineering and evaluations]
- Judge the end result, not whether set steps were followed. For work that changes state, check a few points where a specific change should exist. [Effective evaluation of agents; Appendix]
- For research reports, grade factual accuracy, citation accuracy, completeness, source quality and tool efficiency. One judge call giving 0.0 to 1.0 scores and a pass or fail was the most consistent setup here. [Effective evaluation of agents]
- Start testing with about 20 realistic queries. Early prompt changes have effects large enough to see in a small set. [Effective evaluation of agents]

## Watch out
- Agents used about 4 times the tokens of chat, and multi-agent systems about 15 times. Reserve them for work worth that cost. [Benefits of a multi-agent system]
- The 90.2% gain over a single agent was on Anthropic's internal research eval, with Claude Opus 4 leading Claude Sonnet 4 subagents. [Benefits of a multi-agent system]
- The post said most coding tasks had fewer parts that can truly run in parallel than research. That was June 2025; later posts describe large coding teams. [Benefits of a multi-agent system]
- The effort scale was tuned for this product and these older models. Use it as a starting point.
