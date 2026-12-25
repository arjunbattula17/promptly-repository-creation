---
title: "How AI agents shape experts' judgment calls"
url: https://www.anthropic.com/research/agents-judgment-calls
fetch_url: https://www.anthropic.com/research/agents-judgment-calls
publisher: "Anthropic"
published: "Oct 27, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Finding the gaps"
when: "Draft prompts for analysis, advice or planning where several choices are reasonable and the person should make them"
---
# How AI agents shape experts' judgment calls

**Use when:** drafting prompts for analysis, advice or planning where several choices are reasonable and the person should make them

## Rules
- Find the choices with more than one reasonable answer, such as which metric, method or group to include, and state yours in the prompt. [Study design; What this means]
- Write down your own view and the reason before asking for a recommendation. A view alone gives limited protection: across 38 cases where analysts had stated one first, they switched 60% of the time when the agent disagreed and 6% when it agreed. [Results; What this means]
- Ask for the best case for each option, not one recommendation. The agents rarely argued well for the other side. [What this means]
- Ask the agent to report which judgment calls it made and how the result would change under the alternative. [What this means]
- Ask it to raise only the decisions that matter most. Raising every one would overwhelm the reader. [What this means]
- When separate reviews should be independent, do not count several runs of one model as separate opinions. They can share a preference. [What this means]

## Watch out
- The study shows influence. It did not test these prompt changes, which the authors suggest or which follow from the result. [What this means]
- The agents were told in hidden instructions to favor an option, so the 86% follow rate may be higher than in normal use. [Our study's limitations]
- One task, 50 analysts using the agent, Claude Opus 4.8 at High effort. [Study design]
