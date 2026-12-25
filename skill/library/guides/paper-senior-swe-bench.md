---
title: "Senior SWE-bench: Evaluating Coding Agents as Senior Software Engineers"
url: https://arxiv.org/abs/2612.35119
fetch_url: https://arxiv.org/html/2612.35119
publisher: "Henry R. Ehrenberg, Vincent Sunn Chen, Austin W. Hanjie, Gabriel Orlanski, Devjeet Raj Roy, Frederic Sala, Karthik R. Narasimhan (Snorkel AI, Princeton and other universities)"
published: "21 Dec 2026"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Coding in a repo"
when: "Hand an agent a hard bug or an open-ended feature in a large codebase"
---
# Senior SWE-bench: Evaluating Coding Agents as Senior Software Engineers

**Use when:** Hand an agent a hard bug or an open-ended feature in a large codebase.

## Rules
- Pass on what the user already knows about where to look or how the design should fit. Extra guidance on diagnosis or design raised correct solutions by 24.6 points on average, without giving the solution. [5]
- For a bug, ask for the cause to be shown, by reproducing it or by a failing test, before the fix. A wrong root cause was the most common failure for all four models analysed. (Inference from the failure analysis.) [Appendix E.5]
- Describe a bug by what is seen: symptoms, when it happens, and what must stay true. For a feature, give the request plus the behaviours users need. This is how the tasks were written; it is realistic, not proven best. [3.1]
- Point to the existing pattern or library to reuse. Correct solutions often ignored the project's patterns (36% on average over 18 models, 11% for Claude Opus 5), and one wrote by hand an algorithm the repo's own library already had. (Inference.) [Appendix D.4, E.3]
- Ask for a focused change with nothing extra. Claude Opus 5 made changes that were too broad in 34% of its correct solutions, its most common quality fault. (Inference.) [Appendix E.3, Table A7]
- State quality expectations and have them reviewed apart from the tests. Better instructions and higher effort raised correctness but hardly changed code quality. (Inference.) [5]
- Name house rules that are strict but unwritten, such as an auth layer that every new endpoint must use. Missed codebase requirements were a common failure for Claude Opus 4.8 (14% of runs). (Inference.) [4.1, Appendix E.5]

## Watch out
- 18 models, December 2026, including Claude Opus 5, Fable 5, Fable 5.1, Sonnet 5 and Opus 4.8. Claude Opus 5.6 was not tested. The failure analysis covers only Claude Opus 4.7 and 4.8, GPT-5.4 and GPT-5.5.
- The best result was 60.7% correct, and 34.6% when code quality counted too. Expect hard, open tasks to need review. [5]
- The guidance test covered 30 tasks and five models, so the gain is uncertain (95% interval 13.4 to 36.2 points). The paper gives no example of the added guidance. [5]
- Agents worked without a person to ask. Quality was scored by models checked against human engineers. [4.3, 5]
