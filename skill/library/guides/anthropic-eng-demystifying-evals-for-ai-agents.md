---
title: "Demystifying evals for AI agents"
url: https://www.anthropic.com/research/demystifying-evals-for-ai-agents
fetch_url: https://www.anthropic.com/research/demystifying-evals-for-ai-agents
publisher: "Anthropic"
published: "Jan 9, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Defining and checking \"done\""
when: "Write acceptance criteria, test tasks, grading rubrics or LLM-judge prompts for code, support, research or computer use"
---
# Demystifying evals for AI agents

**Use when:** writing acceptance criteria, test tasks, grading rubrics or LLM-judge prompts, for code, support, research or computer use

## Rules
- Write success criteria that two experts would score the same way without talking. If they would not agree, the task needs more detail. [Step 2]
- Put everything the check depends on in the task text, including file paths and output formats. An agent should not fail because the spec left something out. [Step 2]
- Match the wording of the goal to the check. Asking to reach a threshold while grading on exceeding it penalizes agents that follow instructions. [Step 5]
- Make a reference solution that passes every check before trusting the checks. [Step 2]
- If every attempt fails, suspect the task before the model. A 0% pass rate over many tries usually means the task is broken. [Step 2]
- Test both when a behavior should happen and when it should not. One-sided tests create one-sided behavior, such as searching for everything. [Step 3]
- Prefer checks a machine can run. Use a model judge where judgment is needed, and people to spot-check. [Step 5]
- Grade what was produced, not the exact path or order of tool calls. Agents often find valid routes the author did not expect. [Step 5]
- Check the real outcome, not the claim. "Booked" in the reply is not a reservation in the database. [The structure of an evaluation]
- Give partial credit on tasks with several parts. [Step 5]
- In a judge prompt, allow an answer such as "Unknown" when evidence is missing, to avoid invented verdicts. [Step 5]
- Write a clear rubric for each quality and judge each one separately, rather than asking one judge to cover them all. [Step 5]
- Compare the judge with human experts before relying on it, then recheck now and then. [Step 5]
- Do not reject right answers over format. One benchmark marked "96.12" wrong when expecting "96.124991…". [Step 5]
- Design checks so the only way to pass is to solve the problem. [Step 5]
- Start each trial from a clean environment. Claude has gained an unfair edge by reading git history left from earlier trials. [Step 4]
- For coding tasks, use tests for correctness and a rubric for overall quality. Add other checks only as needed. [Evaluating coding agents]
- For research tasks, check that claims are supported by sources, that named key facts are covered, and that sources are authoritative. [Evaluating research agents]
- For conversations, check the end state, a turn limit and the tone separately. [Evaluating conversational agents]
- Start with 20 to 50 simple tasks taken from real failures and from checks you already do by hand. [Steps 0 and 1]
- Pick the metric by need: at least one success in k tries where one good answer is enough, all k successes where people need it to work every time. At 75% per try, three in a row is about 42%. [Non-determinism]
- Read transcripts of failures. They show whether the agent erred or the grader rejected a valid answer. [Step 6]

## Watch out
- The multi-agent research post found a single judge call with several scores most consistent. This post says to isolate dimensions. Test both on your own task. [Step 5]
- Passing every test means the set can catch regressions but no longer shows improvement. [Step 7]
- Opus 4.5 moved from 42% to 95% on CORE-Bench after grading and scaffold problems were fixed, so low scores can come from the test. [Step 5]
