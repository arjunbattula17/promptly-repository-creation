---
title: "Using PLANS.md for multi-hour problem solving"
url: https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/articles/codex_exec_plans.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/c57984af4a98bdca7fc46ac461f32e184ee98ad9/articles/codex_exec_plans.md
publisher: "OpenAI"
published: "2025-10-07 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Long, unattended or multi-agent work"
when: "Drafting a plan document that a fresh agent must be able to carry out alone over many hours"
---
# Using PLANS.md for multi-hour problem solving

**Use when:** Drafting a plan document that a fresh agent must be able to carry out alone over many hours.

## Rules
- Make the plan self-contained: assume a reader with only the repository and this file, no memory and no earlier plans. [Requirements]
- Open with why it matters to a user: what they can do afterwards and how to see it working. [Requirements]
- Define every special term in plain words and tie it to the files where it appears. [Guidelines]
- Write acceptance as behaviour, such as a request and its expected response, not as "added a HealthCheck struct". For internal changes, name a test that fails before and passes after. [Guidelines]
- Use full repository paths, exact commands, the working directory and short expected output. [Guidelines]
- Settle ambiguity inside the plan and explain the choice. Do not leave key decisions to the reader. [Guidelines]
- Give each milestone its goal, work, result and proof, and make each verifiable alone. [Milestones]
- Use a labelled prototype milestone for a risky unknown, with criteria to keep or drop it. [Prototyping milestones]
- Make steps safe to repeat, and give retry, backup or rollback for risky ones. [Guidelines]
- Keep four live sections: progress, surprises, decision log and outcomes, so work can restart from the file alone. [Living plans and design decisions]
- Name the libraries, interfaces and signatures that must exist at the end. [Skeleton of a Good ExecPlan]
- Tell the agent when to use such a plan (complex features, major refactors) and to go on to the next milestone without asking. [AGENTS.md; How to use ExecPlans]

## Watch out
- OpenAI archived this page: it was removed from the active cookbook in December 2026 and survives only in the repository snapshot linked above. Treat it as advice for older models.
- OpenAI says a very similar file let Codex work for more than seven hours from one prompt. That is an anecdote, not a benchmark.
- The document demands long prose and frequent commits. That is heavy for small tasks and may clash with a user's own commit rules.
- Scope: written for Codex with gpt-5.2-codex.
