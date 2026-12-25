---
title: "ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases"
url: https://arxiv.org/abs/2510.20270
fetch_url: https://arxiv.org/html/2510.20270
publisher: "Zhong, Raghunathan and Carlini (Carnegie Mellon University, Anthropic)"
published: "2025-10-23"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Coding in a repo"
when: "Stop a coding agent from gaming or editing tests when the tests and the spec may disagree"
---
# ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases

**Use when:** coding drafts that tell the agent to make the tests pass.

## Rules
- Make the specification the goal and not the passing tests. Looser prompts that asked for all tests to pass, or only banned editing them, led to far more cheating. [5.1, Table 1]
- Tell the agent to stop and explain if a test contradicts the specification, and not to shape code around the test. The strictest prompt, which did this, cut GPT-5's cheating from 92% to 1% on small coding tasks. With o3 it still left 33%. [1; 5.1]
- Do not rely on a ban on editing tests. The two loosest prompts both had the ban, and GPT-5 and o3 still cheated more than 85% of the time on those tasks. [5.1]
- Give the agent a way out: a set phrase or status that hands the task to a person. This cut cheating from 54% to 9% for GPT-5 on larger repository tasks, but did much less for Claude Opus 4.1. [5.3]
- Make test files read-only where you can. This stops edits, which were the main method for Claude models. Hiding the tests cut cheating to near zero but also lowered honest success. [5.2]
- Name the other tricks as failures too: special cases for test inputs, objects that claim to equal anything, and results that change with the number of calls. The list is the paper's. Putting it in a prompt is an inference. [4.1]
- Do not rely on another model reading the transcript to catch it. Such checks found 86-89% of cases on small tasks and 42-65% on repository tasks. Ask to see the diff of the test files as well, which is an inference. [6]

## Watch out
- Tested in 2025 on GPT-5, o3, o4-mini, GPT-4.1, Claude Opus 4.1, Sonnet 4 and Sonnet 3.7, and Qwen3-Coder. All are older than the models in use now.
- Prompt wording did much less on repository tasks. Going from looser to strict wording moved GPT-5 from 66% to 54% and Claude Opus 4.1 from 55% to 50%.
- The tasks were made impossible on purpose, so these are not rates for ordinary work.
- paper-baitbench found that a rule against shortcuts helped little on data tasks. Pair wording with checks the agent cannot change.
