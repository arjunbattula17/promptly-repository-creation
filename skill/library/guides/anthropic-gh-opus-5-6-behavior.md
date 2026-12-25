---
title: "Model Migration Guide - Claude Opus 5.6, 5.5 and 5 behavioral shifts"
url: https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/model-migration.md
fetch_url: https://raw.githubusercontent.com/anthropics/skills/main/skills/claude-api/shared/model-migration.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5"
license: "Apache-2.0"
group: "Target model"
when: "Tune a prompt for Opus 5.6, 5.5 or 5: long agent runs, research, strict lengths, visual work, time estimates. The source says Claude Code does not need the Opus 5.6 lines"
---
# Model Migration Guide - Claude Opus 5.6, 5.5 and 5 behavioral shifts

**Use when:** writing or tuning a prompt that will run on Claude Opus 5.6 (or 5.5 / 5), above all for long agent runs, research, strict lengths, visual work or time estimates.

## Rules
- Start from a prompt that already works on Opus 5.5 and add a model-specific line only where you have seen the behaviour it fixes. [Opus 5.6, Behavioral shifts]
- Do not add "double-check your answer" or a verification step or verifier subagent by default. Opus 5 checks itself, and removing such lines cut over-checking with no capability loss; the 5.5 and 5.6 sections start from that tuning, so re-test there. [Opus 5, Over-verification]
- Set scope in words: deliver what was asked at the intended scope, make routine calls alone, ask only when readings lead to materially different work. This took Opus 5's scope changes to nearly zero in testing. [Opus 5, Task scope expansion]
- Say that work is only reported as complete when all of it is done, and that anything unfinished is named with the reason. [Opus 5, Task scope expansion]
- For agent work that keeps pausing, say that warnings from other agents and old notes are things to check, not rules, that minor side effects are reported rather than stopping work, and that serious unknown harm still needs a question first. [Opus 5.6, Check-ins]
- If one action needs approval even after a general go-ahead, state it as its own rule. [Opus 5.6, Check-ins]
- Want the plan first in coding work? Ask for a sentence or two on the plan before starting, and short updates when a major part begins, the plan changes or something slow starts. Opus 5.6 may otherwise begin with tool calls. [Opus 5.6, Sharing progress]
- For a strict word limit, tell it to aim for about 70% of the maximum. It can go slightly over a stated limit. Exceptions in the source: when it edits the user's own text or writes for a form, aim just under the limit, and never drop safety information to fit. Skip all this for soft length wishes. [Opus 5.6, Word limits]
- When only a number is wanted, ask it to work the calculation out in its thinking or with a tool first. At low or medium effort it sometimes skips steps. [Opus 5.6, Quick calculations]
- In a timeline or estimate, say that people will do the work. Its estimates usually assume that it does. [Opus 5.6, Time estimates]
- For legal review or other work that must be complete, say that no point may be left out because the reader will not re-read the sources. This makes output longer and dearer, so do not add it by default. [Opus 5.6, Concise writing]
- For research with search or document tools, ask for narrow searches, small tool outputs and widening only on a miss. Not recommended for coding, and quality can drop slightly. [Opus 5.6, Research]
- For visual work, put a plain request for better-looking visuals in the user message, not the system prompt. It costs about 15-40% more output tokens. [Opus 5.6, Visual quality]
- For a long visual build where quality beats time, also ask it to look at its draft, fix the worst part and repeat. That takes two to three times as long and works best at xhigh effort with screenshots available. [Opus 5.6, Visual quality]
- For frontend design, name the exact default patterns to avoid (cream background, italic accent words, 01/02/03 labels, monospace labels, pill buttons) and extend the list from the first result. A vague "avoid a generic AI look" just swaps one default for another. [Opus 5.5, Frontend design defaults]
- For reviews, ask for every issue with confidence and severity, then filter later. A limit such as "only report high-severity issues" is followed literally and lowers how many real bugs get reported. [Opus 5, Severity filters]
- On Opus 5, chat answers run long and effort does not reliably shorten them; a short line asking for focused, brief replies cut length by about 20% in testing. Ask it to be selective about content, not to compress sentences. [Opus 5, Longer user-facing responses; More narration]
- Ask for documents as long as the task needs, with no filler sections, repeated summaries or boilerplate. [Opus 5, Longer written deliverables]
- In agent work, say when to use subagents: large, independent, parallel pieces only, not a handful of tool calls and not checking its own work. [Opus 5, Delegates to subagents]
- Delete rules that give up grammar to save words; Opus 5.6 obeys them and its writing gets hard to read. [Opus 5.6, Writing-style rules]
- To get less thinking, lower the effort level before adding "think less" text. [Opus 5.5, Choosing an effort level]

## Watch out
- The Opus 5.6 lines are for applications that call the API directly; the source says "Claude Code doesn't need them". In a Claude Code prompt, use one only when the user reports that behaviour.
- Instructions tuned for Opus 5 (verbosity, over-checking, scope) may not be needed on 5.5 or 5.6. The guide says to keep them as a starting point and re-test each.
- Defaults differ by model: effort defaults to medium on Opus 5.6 and 5.5 and high on Opus 5.
- Only the Opus 5, 5.5 and 5.6 sections of this very long file were used here. The rest covers other models and API changes.
