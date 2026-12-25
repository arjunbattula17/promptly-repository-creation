---
title: "ChatGPT Enterprise Prompting Guide"
url: https://github.com/openai/openai-cookbook/blob/main/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide.md
publisher: "OpenAI"
published: "2026-04-27 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Research, analysis and writing"
when: "Drafts for everyday knowledge work: summaries, emails, document searches, memo reviews and market research"
---
# ChatGPT Enterprise Prompting Guide

**Use when:** Drafts for everyday knowledge work: summaries, emails, document searches, memo reviews and market research.

## Rules
- Write it as a handoff to a capable new intern: what you are working on and why, the task, and what good looks like. [Mindset]
- Test it on an outsider: would someone outside your team know what you want without more explanation? [Mindset]
- Settle four things first: needed context, the single output, format and settings, and how you will judge it. If you cannot describe good in one or two sentences, scope is not ready. [Scope the problem]
- Aim for one prompt, one deliverable. More items in one request usually means thinner treatment of each, so split them. [Scope the problem]
- Use headings such as Context, Instructions and Constraints. Add, drop or rename them to fit; this is not a fixed template. [Write the prompt clearly]
- State audience and tone, length and shape, what to cover and ignore, non-negotiables, and acceptance criteria. [Additional Information]
- Say what to write when information is absent, such as "not specified" or an open-questions list, and forbid invented details. [Improve accuracy; Summarize a Document]
- For factual or high-stakes work, ask for sources or quotes from the material, mark uncertain claims, and list assumptions made. [Improve accuracy]
- For searches across internal documents, rank the sources by authority, say how to settle conflicts between them, and ask for discrepancies to be shown. [Search for (Apps)]
- For a review in a role, name what that role protects, the areas to examine, and the form of verdict. Ask why each issue matters and how to fix it. [Adopt a Persona]
- For research that feeds a decision, give the decision, a weighted rubric, rules for evidence dates, how to label proxies, and ask what would change the ranking. [Research for]
- When improving a prompt with a model, have it ask you questions and play back the goal before writing the final version. [Meta-prompting]
- Check accuracy with 5 to 10 questions whose answers you already know. [Improve accuracy]

## Watch out
- Asking a model to rewrite the prompt is the wrong tool when the task is simple, the source document is missing, or the requirements are still unclear. [When not to meta-prompt]
- The guide offers no measurements for these rules. Its long "excellent" examples show the thoroughness possible, not a required length.
- Scope: written for ChatGPT Enterprise.
