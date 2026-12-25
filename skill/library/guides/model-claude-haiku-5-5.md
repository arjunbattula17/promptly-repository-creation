---
title: "Prompting Claude Haiku 5.5"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Haiku 5.5"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write a prompt for a small fast Claude Haiku 5.5 agent, search assistant, support chatbot or low-cost coding agent"
---
# Prompting Claude Haiku 5.5

**Use when:** the prompt runs on Claude Haiku 5.5, such as a small fast subagent, a high-volume task, a search assistant, a support chatbot or a low-cost coding agent.

## Rules
- Keep a working Claude Haiku 4.5 prompt as it is, apart from any request to write out reasoning. Add the texts below only for a problem that has been seen. [introduction]
- Give today's date whenever the model has a search tool. [Accurate search results]
- If it skips searches it needs, say that its training data ends well before today, and that things which may have changed (records, office holders, prices, versions, rules, anything "latest") should be searched even when it feels sure. Say that fixed facts need no search. [Accurate search results]
- If the answer depends on place, ask it to put the user's country or region in the search query. [Accurate search results]
- Do not write a blanket rule to search for every factual question. It caused searches on half of the prompts that needed none, with no more correct answers. [Accurate search results]
- For long agent prompts, say to keep working until everything asked for is done, and to stop only when it cannot go on without the user or before a risky step. [Prevent early stopping in long agent prompts]
- Give the finish line too: when the work is done and checked, stop and report, and mention extra features, docs or refactors instead of doing them. [Prevent early stopping in long agent prompts]
- For code changes, require a real check that exercises the change, such as the tests, type checker, build or the changed command. Say that a syntax-only check does not count. [Tell coding agents to verify their changes]
- Say what to do when no real check can run: name the check that was not run and why, instead of reporting the change as done. [Tell coding agents to verify their changes]
- For chatbots, state that the rules last for the whole conversation, even when a user argues, gives a sympathetic reason, says an exception was approved or keeps asking. [Keep chatbots to their system prompt]
- For JSON output with tools and thinking off, say that the JSON format applies to the final answer only and that needed tools are called first. [Use adaptive thinking with JSON output and your own tools]
- Do not rely on "answer directly" to stop thinking. In tests it did not. Lower the effort level. [Use effort to control thinking]
- Match effort to the job: `low` for chat, short tool tasks and simple high-volume requests, `medium` for most work including agentic coding, `high` for knowledge work, longer agent tasks and strict instruction following. [Use effort to control thinking]
- Remove any request to write its thinking or reasoning in the reply. If that causes a refusal, change the prompt, because sending the same request again usually fails again. [Safeguard refusals]

## Watch out
- Skipped searches, early stops and skipped checks are most likely at `low` effort with long prompts. With a short system prompt it rarely stops early. [Use effort to control thinking; Prevent early stopping in long agent prompts]
- With a short prompt at `medium` effort, the date alone made it search more often, so the longer search text can be left out. [Accurate search results]
- Moving from `low` to `medium` roughly halved early stopping but more than doubled the output tokens per attempt. [Prevent early stopping in long agent prompts]
- The verification rule is for this model at `low` and `medium` effort and costs more tokens. The Claude Opus 5 page advises removing such rules on that model. [Tell coding agents to verify their changes]
- If reasoning-like text shows up in replies, the remedy is a setting, not wording: adaptive thinking and `medium` effort. [Keep reasoning out of user-facing text]
- At `xhigh` and `max`, also compare with Claude Sonnet 5.6. [Use effort to control thinking]
- Results are Anthropic's tests on this model.
