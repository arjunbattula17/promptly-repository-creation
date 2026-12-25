---
title: "Optimize Prompts"
url: https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/Optimize_Prompts.ipynb
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/Optimize_Prompts.ipynb
publisher: "OpenAI"
published: "2025-07-14 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Finding the gaps"
when: "Checking a draft for contradictions, loose output formats and examples that break its own rules"
---
# Optimize Prompts

**Use when:** Checking a draft for contradictions, loose output formats and examples that break its own rules.

## Rules
- Run three separate checks: contradictions, output format, and examples against rules. [System Overview]
- Count a contradiction only when two clauses cannot both be followed. Repetition and overlap are not contradictions. [Defining the Agents]
- To resolve one, keep the clause that serves the prompt's intent and remove or merge the other. [Defining the Agents]
- If structured output is needed, look for missing fields, unclear types, unspecified order and no error case. Then add an output section with a schema or example. [Defining the Agents]
- Check that every sample answer obeys the stated rules. Models may copy the example and ignore the rule. [Example 2]
- Judge samples only against explicit, quotable rules, not taste. If unsure, do not flag. [Defining the Agents]
- Fix the instructions first, then rewrite only the flagged sample answers and keep the user turns as they were. [Understanding the Optimization Workflow]
- Do not add new policies or scope while rewriting. [Defining the Agents]
- When writing a checker prompt, give it one narrow purpose, defined terms, steps, an out-of-scope list and a fixed output. [Best Practices in Agent Instructions]

## Watch out
- OpenAI archived this page: it was removed from the active cookbook in December 2026 and survives only in the repository snapshot linked above. Treat it as advice for older models.
- The checkers were tuned on 20 hand-labelled cases and labelled all 20 correctly. That is a small set, and it was also the tuning set.
- Scope: tested with GPT-4.1.
