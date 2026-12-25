---
title: "Prompt library"
url: https://code.claude.com/docs/en/prompt-library
fetch_url: https://code.claude.com/docs/en/prompt-library.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Pick the shape of a good short prompt for a known task type, coding or not, and spot the one detail a draft is missing"
---
# Prompt library

**Use when:** you want the shape of a good short prompt for a known task type, coding or not, or need to decide what single detail a draft is missing.

## Rules
- Describe the outcome and let Claude find the files. A path is not required when the goal is clear. [What makes these prompts work]
- Put the check in the same prompt: run it, test it, compare it or verify it, so Claude iterates after the first attempt. [What makes these prompts work]
- Name an existing file, page or past document to match. This works for prose too: have Claude read earlier examples to learn structure and voice before it drafts. [What makes these prompts work; prompt list]
- For performance, size or coverage, give the metric and the threshold, and where useful the current value. [What makes these prompts work; prompt list]
- Paste or `@` the error, log, screenshot, plan output or data file, so Claude reads the source and not a description of it. [What makes these prompts work]
- Say how the answer should look: format, length or audience. Stating the user's role helps pitch an explanation. [What makes these prompts work; prompt list]
- To hold back edits, ask for a plan and the list of files that would change, and say not to edit anything yet. [prompt list: Plan a multi-file change]
- For a visual build, ask Claude to screenshot the result, compare it with the original and fix the differences. This needs a way to render, such as the Desktop app, the Chrome extension or a Playwright MCP server. [prompt list: Implement from a screenshot]
- For a bulk text change, include close variants, ask to see each match in context before the edit, and name what to leave alone. [prompt list: Find and update copy]
- For a build error, ask for the root cause to be fixed and for the build to be shown working. [prompt list: Fix a build error]
- For an incident, name the symptom and when it began, list the places to look, and ask for the most likely cause. [prompt list: Investigate a production incident]
- For a document review, list the kinds of problem to look for and say who sees it next. [prompt list: Catch issues before formal review]
- For copy variations, give the performance data, the number wanted and the character limit. [prompt list: Generate variations]
- When correcting Claude, name the exact constraint it broke and say what to keep and what to undo. [prompt list: Course-correct; Narrow the scope]
- When a prompt works and will be used again, suggest saving it as a skill. [Related resources]

## Watch out
- The page calls its prompts "starting points rather than scripts". Replace names and numbers with the user's own. [introduction]
- Prompts that use an issue tracker, GitHub, logs or a data warehouse need that tool connected first. Check before writing one. [prompt list]
