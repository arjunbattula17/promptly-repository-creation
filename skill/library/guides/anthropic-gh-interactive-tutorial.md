---
title: "Anthropic's Prompt Engineering Interactive Tutorial"
url: https://github.com/anthropics/prompt-eng-interactive-tutorial
fetch_url: https://raw.githubusercontent.com/anthropics/prompt-eng-interactive-tutorial/master/Anthropic%201P/09_Complex_Prompts_from_Scratch.ipynb
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude 3 Haiku, Claude 3 Sonnet (retired models)"
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Give a vague or messy draft its basic structure, or check which parts of a complex prompt are missing. The README says it is no longer maintained"
---
# Anthropic's Prompt Engineering Interactive Tutorial

**Use when:** giving a vague or messy draft its basic structure, or checking which parts of a complex prompt are missing.

## Rules
- Treat Claude as someone new to the job who knows only what you write. Test: could a colleague follow the prompt and produce what you want? [Ch. 2]
- Ask directly for what you want, including no preamble, one definite choice, or a longer answer. [Ch. 2]
- Give a role with context, and say who the audience is. Both change tone and content. [Ch. 3]
- Wrap every piece of supplied material in XML tags so it cannot be read as instructions. No tag names are special. [Ch. 4]
- Fix typos and grammar in the prompt. Claude mirrors the quality of what it reads. [Ch. 4]
- Name the output format and, if a program or person must pick the answer out, the tags to put it in. [Ch. 5]
- Use examples for tone and format; they are often easier than describing the style. Include the tricky and edge cases, each in its own tags. [Ch. 7, Ch. 9]
- Give Claude a way out: say it may answer that it does not know. [Ch. 8]
- For long documents, have it pull relevant quotes first, judge whether they answer the question, then answer. [Ch. 8]
- Use this order as a starting point: context and role, tone, detailed rules, examples, input data, the immediate request, output format. Not every prompt needs every part. [Ch. 9]
- In a long prompt, put the actual request and the output format near the end, after the documents. [Ch. 8, Ch. 9]
- Start with more elements until the prompt works, then trim. [Ch. 9]
- When asking for a fix or a second look, say what to do if nothing is wrong, or Claude may change correct work. [Appendix 10.1]

## Watch out
- The README says it is "No longer maintained", was written for retired models, and will be archived on or after December 21, 2026. It points to the current prompting best practices page.
- Its advice to make Claude think "out loud" is outdated for current models with built-in thinking (see anthropic-gh-prompt-audit).
- Prefilling the reply, temperature settings and the hand-written tool format are API techniques for old models. Current models reject prefill.
- The claim that Claude tends to pick the second of two options was an observation on Claude 3 Haiku.
- The repository has no licence file. An almost identical copy sits in anthropics/courses under CC BY-NC 4.0.
