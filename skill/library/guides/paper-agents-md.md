---
title: "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
url: https://arxiv.org/abs/2602.11988
fetch_url: https://arxiv.org/html/2602.11988
publisher: "Thibaud Gloaguen, Niels Mündler-Sasahara, Mark Niklas Müller, Veselin Raychev, Martin Vechev (ETH Zurich, LogicStar.ai)"
published: "12 Feb 2026, revised 29 Sep 2026"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Prompts that other people or systems reuse"
when: "Write or trim an AGENTS.md or CLAUDE.md file, or decide how much repo background a coding prompt needs"
---
# Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

**Use when:** Write or trim an AGENTS.md or CLAUDE.md file, or decide how much repo background a coding prompt needs.

## Rules
- Include only what the agent needs and cannot find in the README or code: unusual conventions, required tools, non-functional requirements. [1, 6]
- Leave out overviews of the repository and lists of folders. They did not help agents reach the right files sooner. [4.3]
- Name the exact tool when the repo expects a particular one. Agents used `uv` 1.6 times per task when it was mentioned and almost never when it was not. [4.3]
- Treat each line as an instruction that will be carried out and paid for. Extra testing and exploring that a file asks for raised cost by up to 23%. [4.2, 4.3]
- Do not have a model generate the file and leave it as it is. Generated files did not improve results and did worse than files written by the developers. [4.2]
- Write a fuller overview only for a repo with little or no documentation. With all docs removed, generated files raised success by 2.7% on average, in a test that left out Claude Code. [Appendix B]
- Give the task itself a precise description: steps to reproduce, expected and observed behaviour, and a specification. Rewriting benchmark issues in this form raised success by roughly 15%. (Inference; the paper did this to build a fair test and used the known fix to write them.) [3.2, Appendix C]

## Watch out
- Agents: Claude Code with Sonnet 4.5, Codex with GPT-5.2 and GPT-5.1 mini, Qwen Code with Qwen3-30b-coder, 2025 and 2026. All are older than the models in use now.
- The effect on success was small and not significant either way: -0.5% and -2% for generated files, +2.4% for developer files, which helped every agent except Claude Code. [4.2]
- Python only, one run per task, and success meant passing tests. Effects on other qualities, such as efficiency and security of the code, were not measured. [4.1, 5]
- The first version of the paper said context files tend to lower success. The September 2026 version says they do not generally improve it. Cite the later one.
