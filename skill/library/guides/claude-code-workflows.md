---
title: "Orchestrate subagents at scale with dynamic workflows"
url: https://code.claude.com/docs/en/workflows
fetch_url: https://code.claude.com/docs/en/workflows.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write prompts that cover many files or sources, need findings cross-checked, or repeat rounds until nothing new appears"
---
# Orchestrate subagents at scale with dynamic workflows

**Use when:** the draft covers many files or many sources, needs findings cross-checked, or repeats rounds until nothing new appears.

## Rules
- Suggest a workflow when the task is bigger than one agent can hold, or when the same step must run on many items. For a few delegated tasks, plain subagents are enough. [When to use a workflow; Example workflow prompts]
- Ask for it directly, in words such as "use a workflow", or with the keyword `ultracode`. Claude treats either as consent. [Ask for a workflow in your prompt]
- State the unit of work and the exact set: each route handler under a folder, each changed file in the PR, each competitor. [Example workflow prompts]
- Ask for each finding to be checked by an agent that tries to disprove it before it is reported. [Audit many files for the same issue]
- For edits across files, say that each file is worked on in its own isolated copy and that each result is verified. [Migrate many files in parallel]
- Give a stop rule for open-ended loops: the check passes, or two rounds in a row bring nothing new or no progress. [Keep fixing until a check passes; Find issues until the list stops growing]
- Say how results are combined, such as one ranked summary without duplicates. [Review every changed file and write one summary]
- Settle every decision before the run, because it takes no user input while running. If the user must sign off between stages, write one workflow per stage. [Behavior and limits]
- Suggest a trial on a small slice first, such as one folder or a narrow question, to see the cost. [Cost]
- State the scale if it matters. The default size guideline is medium, fewer than 10 agents (small, fewer than 5, on Pro), and a prompt that asks for another scale overrides it. [Set a size guideline]
- Name a smaller model for stages that do not need the strongest one. [Cost]
- For a cited research report on one question, use `/deep-research <question>`. [Bundled workflows]

## Watch out
- `ultracode` works only in a prompt the user types. It does not start a workflow from `-p`, a scheduled task, a webhook or an unmarked SDK message. [Where the keyword works]
- To mention the word without starting a workflow, put it in backticks. [Dismiss or turn off the keyword]
- A workflow can use far more tokens than the same task in conversation and counts toward plan limits. [Cost]
- Limits: 1,000 agent calls per run, 4,096 items per list, and 16 agents at once by default. Only the last can be raised with a setting, and it is lower on machines with few CPUs. [Behavior and limits]
- On Pro, the user must first turn workflows on in `/config`. [introduction]
