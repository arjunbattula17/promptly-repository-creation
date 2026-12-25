---
title: "Using Goals in Codex"
url: https://github.com/openai/openai-cookbook/blob/main/examples/codex/using_goals_in_codex.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/codex/using_goals_in_codex.md
publisher: "OpenAI"
published: "2026-05-09 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Long, unattended or multi-agent work"
when: "Turning a vague long-running objective such as \"make it faster\" or \"reproduce this paper\" into a finish line that can be checked"
---
# Using Goals in Codex

**Use when:** Turning a vague long-running objective such as "make it faster" or "reproduce this paper" into a finish line that can be checked.

## Rules
- Start with three parts: the outcome, how it will be checked, and a constraint that must hold. [Quickstart]
- Put a number and a named benchmark in the outcome, such as p95 latency below 120 ms on a named benchmark, and say which test suite must stay green. [Quickstart]
- Define the measurement when conventions differ. The page fixes the percentile method because another convention can flip a close decision. Say whether a limit is strict or inclusive. [Generate the goal; Check the evidence]
- Ask for the supporting measurements with the answer, so a calculation error can be told apart from an ignored constraint. [Ask Codex to choose]
- Say what to do if the check cannot run: name the missing input and mark which parts are unverified. [Quickstart]
- If you do not yet know what to measure, ask for a plan first. [Quickstart]
- Keep the original measurements and acceptance rule fixed when asking for another attempt. [Check the evidence]
- For research, have every result labelled reproduced, approximate, contradicted or blocked, with the missing input named for each gap. [Apply the same approach to research]
- For large tasks, point to a file holding the test matrix and acceptance criteria instead of packing it all into the goal. [Steer a longer task]
- A fuller goal covers six things: outcome, evidence that proves it, constraints, allowed files and tools, how to pick the next attempt, and when to stop as blocked. [Original notebook, How to write a Goal]
- Size it so it can be audited but leaves the route open. Fixing one failing test may be too narrow if the cause is upstream; improving the whole system cannot be checked. [Original notebook, Turning a weak Goal into a strong one]
- If data may be missing, a benchmark may be flaky, or proxy evidence is allowed, say so in the goal, with how to handle flaky runs and how to label proxies. [Original notebook, When not to use Goals]

## Watch out
- Use a normal prompt for a one-line edit, a simple explanation or a short review. [Original notebook, When not to use Goals]
- /goal, its subcommands and the 4,000 character limit are Codex features. The way of writing the objective is the part that transfers.
- Three rules come from the earlier notebook that the page links to: https://github.com/openai/openai-cookbook/blob/3e4ad91342e3c558d0156b7102ef1695cc6bfc82/examples/codex/using_goals_in_codex.ipynb
- Scope: the /goal command is Codex only.
