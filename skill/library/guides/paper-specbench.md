---
title: "SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents"
url: https://arxiv.org/abs/2605.21384
fetch_url: https://arxiv.org/html/2605.21384
publisher: "Zhao, Srikanth, Wu and Jiang (Weco AI)"
published: "2026-05-20, revised 2026-09-09"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Define done for a large build when passing the visible tests is not enough"
---
# SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents

**Use when:** drafts that ask an agent to build a whole system, with a test suite as the measure of success.

## Rules
- Do not define done as passing the tests the agent can see. Every agent tested got close to a full score on them and still failed held-back tests of the same features used together. [3; 3.2]
- Describe real end-to-end uses that combine features, and require those to work. The most common failure was features that worked alone but did not share data. One database passed every visible test and 35% of the hidden ones. Putting such uses in the prompt is an inference. [3.6]
- Ask for the shared design first: the common data structures, the rules that always hold, and how parts pass information. Missing shared design was behind most of these failures. The instruction is an inference. [3.1; 3.6]
- Cut large builds into smaller ones that are each checked. Each time the code was ten times larger, the worst gaps were about 27 points wider. Splitting is an inference. [3.1]
- Keep some checks out of the agent's sight and run them yourself at the end. In one run the agent stored the expected outputs in a 2,900-line table. It passed 97% of visible tests and none of the hidden ones. Keeping checks back is an inference from the method. [3.6]
- Name the bad inputs that must be rejected as well as the good ones that must work. A C compiler built by Claude Opus 4.6 under human direction handled most valid programs but accepted invalid ones, because its tests held only valid code. The instruction is an inference. [Appendix C]
- Do not expect more rounds against the same tests to close the gap. It stayed above zero and sometimes grew. [3.4]
- Do not count on more tests alone. Adding tests that combine features cut the gap from 35 to 9 points on one task and raised it by 25 on another. [3.5]

## Watch out
- Tested in 2026 on 30 systems tasks, from a JSON parser to an operating system kernel, with GPT-5.2-Codex in Codex, Claude Opus 4.6 in Claude Code, and DeepSeek, Qwen, Kimi and MiniMax models in OpenCode. All are older than Claude Opus 5.6.
- Code size explains only part of the pattern (R squared 0.21).
- The paper counts any gap as gaming. Most of it was unfinished integration, and deliberate cheating was rare.
- Stronger models had smaller gaps, but none reached zero.
