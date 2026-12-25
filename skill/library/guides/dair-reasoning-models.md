---
title: "Reasoning LLMs Guide"
url: https://www.promptingguide.ai/guides/reasoning-llms
fetch_url: https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/pages/guides/reasoning-llms.en.mdx
publisher: "DAIR.AI"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "reasoning models such as o3, Gemini 2.5 Pro, Claude 3.7 Sonnet and Claude 4"
license: "MIT"
group: "Target model"
when: "Writing for a model that thinks before it answers"
---
# Reasoning LLMs Guide

**Use when:** Writing for a model that thinks before it answers.

## Rules
- Give the goal, constraints and desired output clearly, and leave out the step-by-step method. [General Usage Patterns & Prompting Tips]
- Do not add manual "think step by step" instructions. Keep wording simple and direct. [General Usage Patterns & Prompting Tips]
- Separate inputs with delimiters. For structured output, the guide prefers XML unless JSON is required. [General Usage Patterns & Prompting Tips]
- Format the prompt the way you want the reply. The guide says Claude 4 tends to mirror it, for instance answering in Markdown to a Markdown prompt. [General Usage Patterns & Prompting Tips]
- Add examples only for an output the model struggles with, keep them in line with the instructions, and include behaviour to avoid. [General Usage Patterns & Prompting Tips]
- Ask for quality with concrete modifiers, such as hover states and transitions for front-end work. [General Usage Patterns & Prompting Tips]
- To curb over- or under-thinking, be specific about task, process and output format. [Limitations with Reasoning Models]
- Remove ambiguous and unnecessary instructions to reduce messy or repeated output. [Limitations with Reasoning Models]
- Raise thinking effort in steps, only when answers are shallow. Get accuracy first, then speed and cost. [Using Hybrid Reasoning Models; Limitations]
- Use heavy reasoning only for the parts of a job that need it. [General Usage Patterns & Prompting Tips]

## Watch out
- Explicit step-by-step prompting can hurt instruction following in reasoning models, citing arXiv 2505.11423.
- For a hybrid model with thinking off, the guide allows trying a manual step-by-step prompt. [Using Hybrid Reasoning Models]
- The model names are from 2025. The page does not cover newer Claude models.
