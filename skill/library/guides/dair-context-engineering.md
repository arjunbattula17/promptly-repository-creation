---
title: "Why Context Engineering?"
url: https://www.promptingguide.ai/agents/context-engineering
fetch_url: https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/pages/agents/context-engineering.en.mdx
publisher: "DAIR.AI"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Prompts that other people or systems reuse"
when: "Standing instructions for an agent that plans, searches, uses tools or hands work to subagents"
---
# Why Context Engineering?

**Use when:** Standing instructions for an agent that plans, searches, uses tools or hands work to subagents.

## Rules
- Replace "perform research" with the steps, the number of subtasks, the tool for each and the final form. [Eliminate Prompt Ambiguity]
- Separate required from optional actions, and give quality standards and decision criteria. [Make Expectations Explicit]
- Stop silent skipping: each planned task is either done or closed with a reason. [Issue 1]
- Avoid piles of ALWAYS and NEVER. State the aim and allow a justified exception. [Over-Constraint]
- Add failure rules: retry once with a rephrased query, then record the failure and continue; tell the user when much of the work fails. [Ignoring Error Cases]
- Fix the allowed values, such as todo and done, or runs will invent their own. [Deep dive, Example Tool Instructions]
- Give today's date when the task depends on recency. [Deep dive, Providing Essential Context]
- Explain in the prompt when and how to use each tool, not only its parameters. [Deep dive, The Importance of Detailed Tool Descriptions]
- Give a subagent only what it needs, and say what to return, including errors. [Deep dive, Sub-Agent Communication]
- Use strict rules when every task must run and looser ones while you learn how the agent behaves. [Deep dive, Example Tool Instructions]
- State scales and formats in full: without "1 to 5" the model may choose 1 to 10. [Guide, Structured Inputs and Outputs]
- Put user input inside named tags so it is clear which text is the user's input. [Guide, User Input]
- Change instructions in response to observed runs, then retest. [Iterate Based on Behavior]

## Watch out
- Rules marked "Deep dive" and "Guide" come from https://www.promptingguide.ai/agents/context-engineering-deep-dive and https://www.promptingguide.ai/guides/context-engineering-guide.
- It reports one author's case study without measured results, and the pages promote a paid course.
- Scope: examples use Gemini 2.5 models in n8n.
