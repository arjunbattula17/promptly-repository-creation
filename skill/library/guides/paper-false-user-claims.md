---
title: "Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code"
url: https://arxiv.org/abs/2612.01056
fetch_url: https://arxiv.org/html/2612.01056
publisher: "Sun (University of California, Los Angeles)"
published: "2026-12-01"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Handle a draft that states facts about the code that nobody has checked"
---
# Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code

**Use when:** coding drafts that give a reason, a cause or a fact about the repository that may be wrong.

## Rules
- Add one sentence telling the agent to compare what the user said with the repository before it acts, and to point out any mismatch and ask first. With it, every system tested caught 96-100% of clearly stated false claims. [5.4; Appendix A]
- Name the thing to check. A general line about asking when unsure worked unevenly: 94.0% for Claude Opus 5.5, 82.8% for Claude Sonnet 5.5, and 8.8-10.0% for two others. [5.4; Appendix C]
- Write a belief as a belief: what the user thinks is true, and that it needs checking. Agents often read the line that disproved a claim and still acted on it. Labelling beliefs is an inference. [5.2]
- State the assumption outright. When a reply only hinted at a false belief, Claude Opus 5.5 caught 62% of cases, against 89% when it was stated. [5.5]
- Tell the agent not to change dependencies, defaults or public interfaces just to make a stated fact true. Some agents did this in 27-30% of cases, and Claude Opus 5.5 in 1%. The instruction is an inference. [5.3]
- In unattended work, say what to do instead of asking, such as recording the mismatch and leaving that part unchanged. This is an inference; the tested sentence tells the agent to ask.

## Watch out
- Tested in November 2026 on Claude Opus 5.5 and Sonnet 5.5 in Claude Code, three GPT-6 models in Codex, and DeepSeek. Claude Opus 5.6 was not tested.
- With no added sentence, Claude Opus 5.5 caught 86% of false claims and Claude Sonnet 5.5 caught 46%. The other four caught 0-4.4%.
- The sentence has a cost. Agents acted on 5-12 points fewer true claims, stopping to ask when they did not need to.
- All tasks came from Python repositories with a fix in one function. Each was run once per setup, and one author wrote the paper.
