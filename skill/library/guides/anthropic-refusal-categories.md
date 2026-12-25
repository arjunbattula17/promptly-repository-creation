---
title: "Refusal categories"
url: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories
fetch_url: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Checking a draft for wording or topics that a safety classifier may decline, above all requests to show reasoning"
---
# Refusal categories

**Use when:** Checking a draft for wording or topics that a safety classifier may decline, above all requests to show reasoning.

## Rules
- Do not ask for thinking or reasoning word for word, in full, or in a fixed slot. That includes `<thinking>` or scratchpad sections, a `reasoning` field in JSON or a tool input, and a running log of private notes. [Reasoning extraction]
- To learn why, ask for a short explanation or the evidence behind the result. [Reasoning extraction]
- To learn what was done, ask for a summary of the actions taken. [Reasoning extraction]
- Check system prompts, Skills, tool descriptions and examples too. Examples that show reasoning in tags might also trigger a refusal. [Reasoning extraction]
- If a reasoning request is refused, reword the prompt. Another model is not the recommended fix. [Handling by category]
- For security work, keep the request to allowed work such as finding vulnerabilities in source code. High-risk dual-use work is not allowed. [Security and life sciences work]
- Warn the user before a research draft in cryptography, number theory, complexity theory or quantum algorithms goes to Claude Opus 5.6 or Sonnet 5.6, which often refuse such research. Math coursework, applied math and routine cryptography engineering should work. [Math research refusals]

## Watch out
- Models that might return the reasoning refusal: Claude Fable 5, 5.1 and 5.2; Mythos 5, 5.1 and 5.2; Opus 5, 5.5 and 5.6; Sonnet 5.5 and 5.6; Haiku 5.5.
- Claude Opus 5.6 may decline some biology requests that Opus 5.5 answers, and more requests on LLM development such as pretraining research. Its safeguards may flag harmless health questions. Claude Sonnet 5.6 can decline more biology requests than Sonnet 5.5.
- Claude Opus 5.5 and Sonnet 5.5 refuse less of the math research. Organizations with blocked legitimate security or life sciences work can apply to a verification program.
- Fallback models and refusal codes are API features.
