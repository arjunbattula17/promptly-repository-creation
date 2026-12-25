---
title: "Doc Co-Authoring Workflow (SKILL.md)"
url: https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md
fetch_url: https://raw.githubusercontent.com/anthropics/skills/main/skills/doc-coauthoring/SKILL.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Finding the gaps"
when: "Ask for a proposal, spec, decision document or other substantial writing. Good source of questions to ask"
---
# Doc Co-Authoring Workflow (SKILL.md)

**Use when:** drafts that ask for a proposal, spec, decision document or other substantial writing.

## Rules
- Ask five things first: type of document, main reader, what should happen after they read it, any template, other constraints. [Stage 1]
- Let the user answer in shorthand or dump everything unordered; do not make them organise it. [Stage 1]
- Fish for the context people forget: why other options were rejected, team history, deadlines, technical dependencies, stakeholder worries. [Stage 1]
- You know enough when you can ask about edge cases and trade-offs without having the basics explained. [Stage 1, Exit condition]
- If there is a file or shared document, read it instead of asking about it. [Stage 1]
- Write the section with the most unknowns first, usually the decision or technical approach. Leave the summary for last. [Stage 2]
- Ask for options to keep, cut or combine before drafting a section. [Stage 2]
- Ask for small edits to the draft, never a full reprint. [Stage 2]
- Near the end, ask what can be removed without losing anything important, and have the whole text checked for contradictions and filler. [Stage 2]
- Test the document on a fresh reader with no context: have it answer 5-10 likely reader questions and report what was unclear or assumed. [Stage 3]

## Watch out
- The full workflow is long and interactive. For one prompt, borrow the opening questions and the fresh-reader test.
- No results are reported.
- This skill folder has no licence file, unlike most others in the repository.
