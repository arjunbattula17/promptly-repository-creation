---
title: "Skill Creator (SKILL.md)"
url: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
fetch_url: https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Prompts that other people or systems reuse"
when: "Write or revise a skill, slash command or any prompt that will be reused many times on different inputs"
---
# Skill Creator (SKILL.md)

**Use when:** writing a skill, a slash command or any prompt that will be reused many times on different inputs, or revising one from feedback.

## Rules
- Before asking anything, pull answers from the conversation: tools used, order of steps, corrections made, input and output formats. Ask the user only to fill gaps and confirm. [Capture Intent]
- Settle four things first: what it should let Claude do, when it should trigger, the output format, and whether test cases are worth having. [Capture Intent]
- Offer test cases when the output can be checked objectively (file transforms, extraction, code, fixed workflows). For writing style or art they often are not needed. [Capture Intent]
- Ask about edge cases, formats, example files, success criteria and dependencies before writing test prompts. Do your own lookup first so the user has less to answer. [Interview and Research]
- Match your vocabulary to the user. Terms like JSON or assertion need clear signs that they know them, or a short definition. [Communicating with the user]
- Write instructions in the imperative and explain why each one matters. All-caps ALWAYS or NEVER is a "yellow flag": try giving the reason instead. [Writing Style; How to think about improvements]
- Show an exact output template when the structure matters, and add input/output example pairs. [Writing Patterns]
- Write for the general case, not for the few examples in front of you. If one problem will not go away, try a different framing rather than a tighter rule. [How to think about improvements]
- Keep it lean. Read what the model did, not just the result, and remove parts that send it into unproductive work. [How to think about improvements]
- When feedback is terse, work out what the user wants and why, then put that understanding into the instructions. [How to think about improvements]
- Put all "when to use" text in the skill's description, with both what it does and the situations. Make it slightly pushy, because Claude tends to under-use skills. [Write the SKILL.md]
- Keep SKILL.md under 500 lines. Move detail to reference files, say when to read each, and give any reference file over 300 lines a table of contents. [Progressive Disclosure]
- If every test run writes the same helper script, bundle that script. [How to think about improvements]
- Test with 2-3 prompts a real person would type: with file names, context, casual wording, even typos. Compare against a run without the skill, or the old version. [Test Cases; Running and evaluating; Description Optimization]
- For trigger tests, make the negatives near misses that share keywords but need something else. Obviously unrelated ones prove nothing. [Description Optimization]
- Write a draft, then reread it with fresh eyes and improve it before showing it. [Writing Style]

## Watch out
- Pushy trigger text is for the description only. The body should explain rather than shout.
- Simple one-step requests may not trigger a skill even with a perfect description, because Claude handles them directly. [How skill triggering works]
- The same file is mirrored in anthropics/claude-plugins-official.
