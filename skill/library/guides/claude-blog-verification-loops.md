---
title: "Building verification loops in Claude Code with skills"
url: https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills
fetch_url: https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills
publisher: "Anthropic"
published: "2026-07-22"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Define 'checked' concretely in coding drafts, or capture a manual check the user repeats every time"
---
# Building verification loops in Claude Code with skills

**Use when:** coding drafts that need a concrete definition of checked, or that repeat the same manual check every time.

## Rules
- Ask the user what they check by hand after each change. That list is what Claude cannot infer, so it belongs in the prompt or a skill. [Writing verification loops]
- Write each check in plain English, as you would for a new teammate on day one. [Writing verification loops]
- Turn project rules into yes-or-no checks. Their example rejects any migration that drops a column without a backfill step. [Writing verification loops]
- If the user cannot say what to check, have Claude propose best practice and let them correct it. The differences are the valuable part. [Writing verification loops]
- Give the exact build and test commands so they need not be guessed. [Built-in verification loops]
- Ask for each violation with its file and line, then the fix. [Make it a skill]
- Try the built-in /verify first. It builds and runs the app and observes the change. [Built-in verification loops]
- Keep an occasional check separate, attach a check tied to one workflow to that workflow, and chain checks only when you always want them all. [Match the check to where it runs]
- After adding a check, run it on a fresh task and confirm it actually fires. [Embedded]

## Watch out
- Chained checks can raise token use, so test them first.
- This is about reusable setup. A one-off small edit does not need its own skill.
