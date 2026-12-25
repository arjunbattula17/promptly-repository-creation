---
title: "Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting"
url: https://arxiv.org/abs/2506.07142
fetch_url: https://arxiv.org/abs/2506.07142
publisher: "Lennart Meincke, Ethan Mollick, Lilach Mollick, Dan Shapiro (Wharton Generative AI Labs, University of Pennsylvania)"
published: "8 Jun 2025"
read: 2026-12-25
scope: model-specific
models: "o3-mini, o4-mini, Gemini 2.5 Flash; also GPT-4o, GPT-4o mini, Claude Sonnet 3.5, Gemini 1.5 Pro and 2.0 Flash"
license: "CC-BY-4.0"
group: "Target model"
when: "Decide whether to keep or add \"think step by step\" for a model that reasons before it answers"
---
# Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting

**Use when:** Decide whether to keep or add "think step by step" for a model that reasons before it answers.

## Rules
- Leave out "think step by step" for a model that already reasons. It gave o3-mini and o4-mini about 3 points and cost Gemini 2.5 Flash about 3, while replies took 20% to 80% longer. [Results]
- Do not swap in longer versions, such as weighing several approaches first. In a test on GPT-4o they made no meaningful difference. [How we Prompt the AI, Figure S3]
- For a model without built-in reasoning, do not demand the answer and nothing else. That stops it from working the problem out and is likely to lower accuracy. [Discussion and Conclusion]
- If such a model must return only an answer, let it reason first and mark the final answer for extraction. (Inference from the previous result.) [Discussion and Conclusion]
- Where every run must be right, test before adding a reasoning request. It raised average scores for models without reasoning, but three of five then got fewer questions right every time. That was against an answer-only prompt. Against a plain question, none of the four models compared got significantly worse. [Results, Table S4]
- Keep a reasoning instruction only if it is specific to the problem. The authors think tailored ones may help more but did not test them. [Discussion and Conclusion]

## Watch out
- Models: Claude Sonnet 3.5, GPT-4o, GPT-4o mini, Gemini 1.5 Pro and 2.0 Flash, and the reasoning models o3-mini, o4-mini and Gemini 2.5 Flash, 2024 to mid-2025. All are older than the models in use now, and no Claude reasoning model was included.
- The reasoning models were compared with a prompt that told them to answer without thinking, not with a plain question. [How we Prompt the AI]
- One benchmark, 198 multiple-choice science questions. For open decisions without a right answer, a later paper found a modest gain even on 2026 models: see paper-context-not-craft.
