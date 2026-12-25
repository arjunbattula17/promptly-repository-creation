---
title: "Context, Not Craft: Situational Context Outweighs Prompting Techniques in LLM Decision Support"
url: https://arxiv.org/abs/2612.36623
fetch_url: https://arxiv.org/abs/2612.36623
publisher: "Jonathan Kuzmanko"
published: "22 Dec 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Research, analysis and writing"
when: "Ask for advice or a recommendation on a decision with no single right answer, at work or elsewhere"
---
# Context, Not Craft: Situational Context Outweighs Prompting Techniques in LLM Decision Support

**Use when:** Ask for advice or a recommendation on a decision with no single right answer, at work or elsewhere.

## Rules
- Put the effort into facts about the case. One added paragraph, about 95 words, raised advice quality by 0.77 on a 5-point scale, against 0.44 for asking for step-by-step reasoning. [The Four Levers]
- Go through seven kinds of fact and ask for those missing: amounts and durations, rules and limits, what each person involved wants, what happens if it goes wrong, what has been tried, deadlines, and options already on the table. [Table 2]
- Prefer facts the model cannot know: this organisation's history, these numbers, these people. The length of the added text did not predict the gain. [What Counts as Good Context]
- Ask hardest about context for decisions about people and resources, where the gain was largest (1.04). It was smallest for planning (0.43) and financial decisions (0.47). Each kind had only two to four scenarios, so this order is a hint. [What Made Context Work]
- Do not add a role such as manager or consultant to improve the advice. On average it changed nothing. The consultant role lowered Claude's scores by 0.33 and raised GPT-5.4's by 0.27. [The Four Levers]
- Do not ask for a draft, a critique and a revision in one reply. It made answers 38% longer and no better. [Response Length]
- Judge the advice by its parts: the real problem, the objectives, at least two different options, their consequences and the trade-off between them. Asking for these parts in the prompt is an inference; the paper uses them only to score. [Practical Implications]

## Watch out
- Models: Claude Opus 4.7, GPT-5.4 and Gemini 3.1 Pro Preview, run in April 2026 with default settings. They are recent but older than Claude Opus 5.6.
- A short request to reason step by step still helped here, by about 0.5 for Claude. This differs from tests on questions with one right answer, and part of the gain came with longer answers. [The Four Levers, Response Length]
- The score measures how well the advice is reasoned, not whether it was right. The author wrote the scenarios and did most of the scoring, and could see which brief was the richer one. [Limitations]
- 20 operations decisions, one run each, a preprint three days old when read. The seven kinds of fact were not tested one by one. [Limitations]
