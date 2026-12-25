---
title: "Choosing a Claude model and effort level in Claude Code"
url: https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code
fetch_url: https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code
publisher: "Anthropic"
published: "2026-07-07"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Diagnose a bad result, or replace 'try harder' wording with better context, a higher effort setting or another model"
---
# Choosing a Claude model and effort level in Claude Code

**Use when:** drafts written after a bad result, or ones that try to buy quality with "try harder" wording.

## Rules
- When a result was wrong, check the prompt first: is it vague, is a tool or skill missing, is the task badly scoped. [What to change when Claude gets it wrong]
- If the prompt was clear, ask whether Claude did not try hard enough or did not know enough. [What to change]
- Skipped files, unrun tests or a half-finished refactor point to higher effort. [Effort: Claude didn't try hard enough]
- Full context, a real attempt and still wrong points to a more capable model. [Model: The problem was too hard]
- Give smaller models specific, directive instructions. Larger models handle ambiguity better. [Model]
- For a library newer than the model, put its documentation in context. Otherwise Claude may produce a plausible API that does not exist. [How model selection works]
- To keep a task short, ask for brevity in the prompt. This guides the model but does not cap it. [Effort, model, and token consumption]
- Use the default effort for most tasks, and treat it as a standing preference rather than a choice for each task. [Picking an effort level]

## Watch out
- Model and effort are settings the user picks. Mention them next to the prompt, not inside it.
- Written when Opus 4.8 and Fable 5 were current. The curves on the page are illustrations, not benchmark data.
