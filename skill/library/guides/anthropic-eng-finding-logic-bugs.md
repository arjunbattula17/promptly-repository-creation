---
title: "Finding logic bugs without general-purpose bug oracles"
url: https://www.anthropic.com/research/finding-logic-bugs
fetch_url: https://www.anthropic.com/research/finding-logic-bugs
publisher: "Anthropic"
published: "Dec 2, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Draft a prompt to find bugs that do not crash, or to audit code against rules it should obey"
---
# Finding logic bugs without general-purpose bug oracles

**Use when:** drafting a prompt to find bugs that do not crash, or to audit code against rules it should obey

## Rules
- Start simple: give the agent the source, the ability to run test inputs, and the task of finding this kind of bug. This beat setups built on fuzzing or symbolic execution. [Agentic code review; Results]
- State the rules the code must never break, if you know them. With the rule supplied, 20 to 21 of 21 past bugs were found; without it, 11 of 21. [Results]
- If you do not know the rules, ask the agent to work them out from the code and its intent, then test each one. [Introduction; Results]
- Or ask for an informal proof that the code is correct, and turn every claim it cannot support into a test input. The proof need not be strict. [Informal correctness proofs]
- Ask for an input that triggers each bug, not only a description. [Methods]
- Let the agent choose its tools. Forcing findings through a fixed method held it back. [Results]

## Watch out
- The method comparison used Claude Mythos 5. In the test without hints, Sonnet 4.5 found 1 bug and Opus 4.5 found 5, while newer Opus models found 9 to 13. [Results]
- Newer models may remember some of the older bugs, which can inflate their scores. On the nine bugs no model remembered, Opus 5 and later still found more (2 to 5) than the 4.5 models (0 to 1). [Methods; Results]
