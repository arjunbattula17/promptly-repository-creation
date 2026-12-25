---
title: "Adaptive thinking"
url: https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive
fetch_url: https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Fixing drafts that try to control how hard Claude thinks, or tasks that got a shallow or an overlong response"
---
# Adaptive thinking

**Use when:** Fixing drafts that try to control how hard Claude thinks, or tasks that got a shallow or an overlong response.

## Rules
- Leave thinking wording out by default. Add it only after you have seen too much or too little thinking. [When to adjust adaptive thinking]
- Change effort before wording. Effort levels are calibrated, and wording is sensitive to exact phrasing. [Set how readily Claude thinks; Best practices]
- To get more thought, say that the task needs multistep reasoning and careful thinking before the response. [Steer thinking from the prompt]
- To steer one turn only, put a short line at the end of that message asking for hard thinking or a direct answer. [Steer thinking from the prompt]
- If a phrase has no effect, use a more direct one. [Best practices]
- In a long conversation, add a reminder on a hard late turn, because thinking per request tends to drop as the conversation grows. [Best practices]
- On Claude Opus 5.6 at `low` or `medium` effort, do not ask for only a number. Have it work out the calculation, or it occasionally skips steps and miscalculates. [Steer thinking from the prompt]

## Watch out
- Asking for less thinking can lower quality on tasks that need it.
- On Claude Fable 5.2, Sonnet 5.5 and Haiku 5.5, a prompt does not reliably reduce thinking. Lower effort instead.
- On Claude Sonnet 5.6, a request to answer directly may lead to errors when a calculation has several steps. Its own prompting guide has tested wording for less thinking.
- No effort level guarantees that Claude thinks on a given request.
