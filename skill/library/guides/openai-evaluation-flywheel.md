---
title: "Building resilient prompts using an evaluation flywheel"
url: https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/evaluation/Building_resilient_prompts_using_an_evaluation_flywheel.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/evaluation/Building_resilient_prompts_using_an_evaluation_flywheel.md
publisher: "OpenAI"
published: "2025-10-06 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Defining and checking \"done\""
when: "Improving a prompt that will run many times on varied inputs, or writing a judge prompt"
---
# Building resilient prompts using an evaluation flywheel

**Use when:** Improving a prompt that will run many times on varied inputs, or writing a judge prompt.

## Rules
- Work in a loop: read failures, measure them, make a targeted change, measure again. [The evaluation flywheel]
- Read about 50 failing outputs first and note what went wrong in plain, specific words, without forcing categories. [Open Coding]
- Then group the notes into a few failure types and count them, so effort goes to the largest. [Axial Coding]
- Write one grader per failure type. Give an accuracy grader the correct value to compare with. [Adding robustness with automatic graders]
- To invent test inputs, choose dimensions such as channel, intent and persona, and generate for each combination. Simply asking for N examples yields near-duplicates. [Expanding datasets with synthetic data]
- Make some inputs harder with irrelevant details, mistakes or slang. [Expanding datasets with synthetic data]
- In a judge prompt, include a few clear pass and fail cases taken from a set kept apart from the test cases. [Aligning your LLM judge]
- Check a judge on how well it finds failures and how well it recognises passes, separately. One that always says pass can be 95% accurate and find nothing. [Aligning your LLM judge]
- Split expert-labelled data roughly 20% for examples, 40% for tuning and 40% for one final check. [Aligning your LLM judge]

## Watch out
- OpenAI archived this page: it was removed from the active cookbook in December 2026 and survives only in the repository snapshot linked above. Treat it as advice for older models.
- Aimed at prompts in production. For a one-off request the full loop costs more than it returns.
- The screens and optimizer it describes belong to the OpenAI Platform.
