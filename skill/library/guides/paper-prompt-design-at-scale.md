---
title: "Prompt Design at Scale: How Format, Instruction Count, and Context Length Shape Instruction Adherence and Hallucination in Large Language Models"
url: https://arxiv.org/abs/2607.19257
fetch_url: https://arxiv.org/html/2607.19257
publisher: "Netanel Eliav (Machine Human Intelligence Lab)"
published: "21 Jul 2026"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "General writing of prompts"
when: "Choose between Markdown, plain text, prose and tables, cut a long rule list, or plan a prompt with very long input"
---
# Prompt Design at Scale: How Format, Instruction Count, and Context Length Shape Instruction Adherence and Hallucination in Large Language Models

**Use when:** Choose between Markdown, plain text, prose and tables, cut a long rule list, or plan a prompt with very long input.

## Rules
- Choose the format for the people who will read and edit the prompt. No format won reliably across five models, and Markdown gave no consistent gain in following rules. (Choosing for readers is an inference; the author's advice is to test formats on your own model.) [4.3, 6, 8]
- For Gemini 3.5 Flash, do not write a long rule list as prose or a table. At 40 and 80 rules it followed 11 to 18 points fewer of them than in plain text. The other four models stayed within about 2.5 points. [4.5]
- Treat about 40 rules in one prompt as the point to redesign, not to reword. Claude Sonnet 5 met every rule in 94% of runs with 10 rules, 75% with 20, 24% with 40 and none with 80. [4.2, 8]
- Past that point, move rules into separate steps, tools or a checking pass. The author recommends this but did not test it. [8, 10]
- Cut long input to what the task needs before it gets near the context limit. Recall was close to perfect up to 64,000 tokens in every format, and format differences appeared from 128,000. (Cutting is an inference.) [5.2]
- For very long input, say what to do when the answer is not found, and have the reply separate not stated from not checked. Near their limits the models refused to answer far more often instead of inventing. (Inference from the result.) [5.5, 8]
- Do not convert pasted material into tables in the hope of accuracy. Tables used 37% more tokens than plain text, and Markdown 26% more, with no steady benefit. [3.3, 6]
- In a prompt that will be reused at scale, test the rules in both the system prompt and the user message. Placement mattered as much as format at 160 rules, in a direction that differed by model. [4.4]

## Watch out
- Models: Claude Sonnet 5, Claude Haiku 4.5, Gemini 3.5 Flash and two Qwen models, July 2026. No Opus model was tested. One author, not peer reviewed.
- Rules were mechanical, such as required and forbidden words, and the long input was an invented encyclopedia. Code, legal text and softer instructions were not tested. [9]
- Refusals on false statements about the text reached 79% for Claude Sonnet 5 at 512,000 tokens and 90% for Claude Haiku 4.5 at 128,000. Made-up facts occurred in none of 5,760 checks. [5.4, 5.5]
- Separate tags for pasted material serve another purpose, telling content from instructions. This paper did not test XML.
