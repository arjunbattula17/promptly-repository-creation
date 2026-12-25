---
title: "Effort"
url: https://platform.claude.com/docs/en/build-with-claude/effort
fetch_url: https://platform.claude.com/docs/en/build-with-claude/effort.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Target model"
when: "Choose an effort level to go with a prompt, or replace wording that tries to control thinking, speed or cost"
---
# Effort

**Use when:** the draft tries to control thinking, speed or cost with wording ("think hard", "be quick"), or the user needs a suggested effort level to go with the prompt.

## Rules
- Treat effort as a setting chosen next to the prompt, not as text in it. It is the recommended control for thinking depth where adaptive thinking is available. [introduction]
- For Claude Opus 5.6, suggest `medium`, the default. Go to `low` where quality holds, and higher only where the gain is worth the cost. [Recommended effort levels: Claude Opus 5.6]
- For Claude Sonnet 5.6, suggest `medium`. If that falls short, try `high` and `xhigh` before `max`, which can use many more tokens for no gain. [Recommended effort levels: Claude Sonnet 5.6]
- For Claude Haiku 5.5, suggest `medium` for most work, `low` for chat, short tool tasks and simple high-volume requests, and `high` for knowledge work, longer agent tasks and strict instruction following. [Recommended effort levels: Claude Haiku 5.5]
- For Claude Fable 5.2, suggest `high`. Use `xhigh` only for the hardest long-running work with a measured gain. [Recommended effort levels: Claude Fable 5.2]
- For older Opus models: `medium` on Claude Opus 5.5. `high` on Claude Opus 5, with `low` or `medium` where quality holds and `xhigh` for demanding coding and agentic work. `xhigh` for coding and agentic work on Claude Opus 4.8 and 4.7. [Recommended effort levels: Claude Opus 5.5, Claude Opus 5, Claude Opus 4.8, Claude Opus 4.7]
- As a general guide, `low` fits simple, fast or cheap tasks such as subagents, `high` fits complex reasoning and difficult code, and `xhigh` fits agentic runs over 30 minutes. Where the advice for a model differs, follow the model's. [Effort levels]
- Expect low effort to go straight to action with fewer tool calls and short confirmations. If the user wants a plan or a fuller summary at low effort, ask for it in the prompt. The second half is an inference from the page's description. [Effort with tool use]
- Expect higher effort to bring more tool calls, plans, detailed change summaries and more code comments. If those are not wanted, say so. The second half is an inference from the page's description. [Effort with tool use]
- On Claude Fable 5.2 and Claude Opus 5, ask for reply length in the prompt, because effort barely changes it or does not reliably shorten it. [Recommended effort levels: Claude Fable 5.2, Claude Opus 5]
- On Claude Opus 4.7 and 4.8, fix shallow reasoning by raising effort before rewording the prompt. If effort must stay low, say that the task needs multistep reasoning, and use a checklist when it has several sections. [Recommended effort levels: Claude Opus 4.8, Claude Opus 4.7]

## Watch out
- The page says effort affects all output, including reply text, but its own notes for Claude Fable 5.2 and Claude Opus 5 say reply length barely or not reliably changes. Ask for length in words. [How effort works; Recommended effort levels]
- Effort is a signal, not a token limit. At low levels the model still thinks on hard problems, only less. [Effort levels]
- A level does not mean the same amount of thinking on different models, so retest after a model change. [Recommended effort levels]
- Defaults differ: `medium` on Claude Opus 5.6, Opus 5.5, Sonnet 5.6 and Haiku 5.5, and `high` on every other model that supports effort. [Default effort level]
- The page describes the API parameter. It does not explain how to set effort in Claude Code.
