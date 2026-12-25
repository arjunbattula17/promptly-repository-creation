---
title: "Building effective agents"
url: https://www.anthropic.com/research/building-effective-agents
fetch_url: https://www.anthropic.com/research/building-effective-agents
publisher: "Anthropic"
published: "Dec 19, 2024"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Choose between one prompt, a fixed sequence of prompts, parallel calls, a review loop or an open-ended agent"
---
# Building effective agents

**Use when:** choosing between one prompt, a fixed sequence of prompts, parallel calls, a review loop or an open-ended agent

## Rules
- Start with the simplest thing that could work. One good prompt with the right material and examples is often enough. Add steps only when they measurably help. [When (and when not) to use agents; Summary]
- Use a fixed sequence when the task splits cleanly into known steps, such as outline, check the outline, then write. Add a check between steps. [Prompt chaining]
- Sort inputs first when they fall into distinct kinds that need different handling. This needs the sorting itself to be accurate. One prompt tuned for one kind can get worse at another. [Routing]
- Run parts in parallel when they are independent, or run the same task several times when you want more confidence. [Parallelization]
- When a task has several separate considerations, give each its own call. Models generally do better with focused attention on one. [Parallelization]
- For code or content review, consider several reviewers with different prompts and set how many must agree, to balance misses and false alarms. [Parallelization]
- Use a lead that splits the work itself when you cannot predict the subtasks, such as a code change across an unknown number of files. [Orchestrator-workers]
- Use a write-then-critique loop when criteria are clear, human feedback would visibly improve the output, and the model can give that kind of feedback itself. Translation and multi-round search are good fits. [Evaluator-optimizer]
- Use an open-ended agent when the number of steps cannot be known and you trust its judgment in that setting. [Agents]
- Require the agent to check progress against real results at each step, such as test output or tool results. [Agents]
- Say when to pause for a person: at checkpoints or when blocked. Add a stopping limit, such as a maximum number of iterations. [Agents]
- Ask the agent to show its plan. [Summary]
- Pick output formats that are easy to write. Avoid ones that need exact line counts or heavy escaping, such as code inside JSON. [Appendix 2]
- Let the model think before it commits to a fixed format. [Appendix 2]
- When describing a tool, include example use, edge cases, input format and how it differs from similar tools. Write it as you would for a junior developer. [Appendix 2]
- Design instructions so mistakes are hard. Changing a tool to require absolute file paths fixed the errors relative paths had caused once the agent left the root folder. [Appendix 2]

## Watch out
- The page carries a note that much of the tooling described has changed since December 2024. It does not say whether the patterns themselves have dated, and points to newer Managed Agents pages for the current approach. [Opening note]
- Agents cost more and errors can compound. Test in a sandbox. [Agents]
- Passing tests shows function only. The post still calls for human review against wider system needs. [Appendix 1]
