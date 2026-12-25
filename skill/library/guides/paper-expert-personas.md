---
title: "Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy"
url: https://arxiv.org/abs/2512.05858
fetch_url: https://arxiv.org/abs/2512.05858
publisher: "Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart Meincke (Wharton Generative AI Labs, University of Pennsylvania)"
published: "5 Dec 2025"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "General writing of prompts"
when: "Judge whether a line such as \"you are a world-class expert\" in a draft should stay"
---
# Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy

**Use when:** Judge whether a line such as "you are a world-class expert" in a draft should stay.

## Rules
- Remove an expert role that is there to make facts or analysis more accurate. For five of six models no expert role helped on hard questions, even when it matched the subject. [Results]
- Use the space for instructions about the task, examples or checks. The authors expect more from these than from a role. [Discussion and Conclusion]
- Keep a role that sets tone, point of view or priorities, such as looking at a plan as a compliance officer would. The paper names these as possible uses but did not test them. [Discussion and Conclusion]
- Turn such a role into what it should change: what to look for, what to put first, how to sound. (Inference.) [Discussion and Conclusion]
- Do not give a narrow role to a task that goes beyond it. Told to be an expert in another field, Gemini 2.5 Flash refused 10.6 of 25 tries per question on average. [Discussion and Conclusion]
- For simple language, describe the reader. Do not tell the model to be a child or a layperson. Such roles often lowered accuracy. (Describing the reader is an inference.) [Results]

## Watch out
- Models: GPT-4o, GPT-4o mini, o3-mini, o4-mini, Gemini 2.0 Flash and 2.5 Flash, 2024 and 2025. All are older than the models in use now, and no Claude model was tested.
- The exceptions were Gemini 2.0 Flash, which gained up to about 9 points from expert roles on one of two tests, and GPT-4o, with a small gain on law. [Results]
- Multiple-choice questions only. An earlier paper with 162 roles and 9 open models reached the same conclusion (arXiv 2311.10054), and paper-context-not-craft found no average gain on open decisions with 2026 models.
