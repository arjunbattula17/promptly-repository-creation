---
title: "An update on recent Claude Code quality reports"
url: https://www.anthropic.com/research/april-23-postmortem
fetch_url: https://www.anthropic.com/research/april-23-postmortem
publisher: "Anthropic"
published: "Apr 23, 2026"
read: 2026-12-25
scope: model-specific
models: "Claude Sonnet 4.6, Claude Opus 4.6, Claude Opus 4.7"
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Add length limits or brevity rules to coding prompts, or edit a shared system prompt or CLAUDE.md"
---
# An update on recent Claude Code quality reports

**Use when:** adding length limits or brevity rules to coding prompts, or editing a shared system prompt or CLAUDE.md

## Rules
- Avoid tight word caps across a whole coding session. A line limiting text between tool calls to 25 words and final replies to 100, unless the task needed more, was linked to a 3% drop on one evaluation and was removed. [A system prompt change to reduce verbosity]
- If you want brevity, limit the final report and leave room for the work itself. This is an inference from that result, not something the post tested. [A system prompt change to reduce verbosity]
- Test each instruction by removing it and comparing. This is how the harmful line was found. [A system prompt change to reduce verbosity]
- Check a prompt change on a broad set of tasks. The first set of evaluations showed no harm. [A system prompt change to reduce verbosity]
- Label guidance written for one model so it is not applied to others. [Going forward]
- When output seems shallow, check the effort setting before rewriting the prompt. More thinking generally gives better output and takes longer. [A change to Claude Code's default reasoning effort]
- For code review, provide the related repositories. Opus 4.7 found the bug with full context, while Opus 4.6 did not. [A caching optimization that dropped prior reasoning]

## Watch out
- The length rule was part of a system prompt and hurt "in combination with other prompt changes". The 3% figure covers Opus 4.6 and 4.7. [Introduction; A system prompt change to reduce verbosity]
- Defaults named in the post (xhigh for Opus 4.7, high for others) are from April 2026. [A change to Claude Code's default reasoning effort]
