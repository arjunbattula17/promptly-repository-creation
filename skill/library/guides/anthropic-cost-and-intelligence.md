---
title: "Optimizing for cost and intelligence"
url: https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
fetch_url: https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Cleaning up an old or overbuilt prompt for a newer model, or writing for long, costly or high-volume runs"
---
# Optimizing for cost and intelligence

**Use when:** Cleaning up an old or overbuilt prompt for a newer model, or writing for long, costly or high-volume runs.

## Rules
- Remove leftovers written for older models: "verify twice", "be maximally thorough", mandatory step-by-step procedures and hand-made reasoning scratchpads. Newer models follow them literally and do extra work. [Audit prompts against the current model]
- Replace a vague double-check with one named check, such as comparing every figure with a fresh lookup before submitting. [Audit prompts against the current model]
- Search for contradictions and resolve them, such as confirming every refund while processing refunds immediately, or a full recap in three sentences. [Audit prompts against the current model]
- When you trim, keep real requirements: policy limits, tone and the quality bar. [Audit prompts against the current model]
- Audit skills and tool descriptions for the same patterns. [Audit prompts against the current model]
- Ask for the answer someone will read, not one that looks thorough. In a loop, long answers are also read back on every later turn. [Set budgets and output caps]
- For sums, counts and filters over a table, point Claude to the file and have it compute with code. Do not paste the table. [Keep data files out of the prompt]
- If speed matters, say that time matters and that an earlier correct result is better. The tests also showed the elapsed time on every request. [Show the model elapsed time]
- When results can be checked, include the check, so only failures are run again at higher effort. [Re-run failures at higher effort]
- Split work across agents when it exceeds one context window. For one dependent chain, a single model at lower effort did better on the earlier models tested. [Orchestrator strategy]
- After a prompt edit, test cases beyond the one you fixed. In one search, an edit fixed 3 target cases and broke 10 others. [Benchmarks referenced, 24]

## Watch out
- Prompt audit test: 44 support tickets. On Claude Opus 5, audited prompts cost 14% less and accuracy rose from 92% to 97%. Removing contradictions, the scratchpad and an outdated thinking setting each restored 7 to 11 points. On Claude Sonnet 5, cost fell 14% at the same accuracy. Claude Opus 5.6 was not tested.
- Table test: Claude Sonnet 5 with thinking off got about 7 of 25 questions right from a pasted 1,862-row CSV and 25 of 25 using code.
- Time test: Claude Opus 5.5 at `medium` took 47% less time on the median DRACO research task and scored 4.1 points lower.
- Answer format test, on Claude Sonnet 5: a one-line answer cost 13% less than two lines, and a six-section memo cost 2.8 times the one-line answer, all with accuracy within noise.
- The page calls its results internal and directional. The caching, batch and output-cap advice is for API callers.
