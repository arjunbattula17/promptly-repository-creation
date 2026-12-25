---
title: "Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents"
url: https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
fetch_url: https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
publisher: "Anthropic"
published: "2026-06-18"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Sort standing rules in a draft ('always', 'never', 'every time') into the prompt, CLAUDE.md, a skill or a hook"
---
# Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents

**Use when:** drafts that contain standing rules ("always", "never", "every time") or ask to set up Claude Code behavior, to decide what belongs in the prompt and what belongs elsewhere.

## Rules
- Keep in the prompt only what applies to this task. Put always-true project facts in CLAUDE.md, procedures in a skill, and file-specific rules in a path-scoped rule. [When to use each method]
- If something must happen every time, such as formatting after each edit, ask for a hook rather than an instruction. [When to use each method]
- If something must never happen, do not rely on wording. Claude follows a "never" most of the time but can fail in long sessions, ambiguous cases or under prompt injection. Ask for a hook or a permission rule. [When to use each method]
- Use a subagent for side work whose intermediate output you will not need again. Use a skill when you want to watch and steer each step. [Subagents]
- Keep CLAUDE.md under 200 lines, as facts and pointers rather than a 30-line procedure. [CLAUDE.md files; When to use each method]
- Write any of these the way you would a prompt: explicit, with the reason for each constraint, and with examples. [CLAUDE.md files]
- Avoid piling up instructions. More of them means each is followed less strictly, above all when some conflict. [Appending the system prompt; CLAUDE.md files]
- Keep personal preferences in user-level files, not the shared project file. [When to use each method]

## Watch out
- A custom output style removes Claude Code's default engineering instructions, including scoping changes and testing before calling work done, unless keep-coding-instructions is set to true.
- The page gives no measurements for how often a prompted rule fails.
