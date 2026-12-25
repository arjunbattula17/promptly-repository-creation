---
title: "Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering"
url: https://arxiv.org/abs/2502.13069
fetch_url: https://arxiv.org/html/2502.13069
publisher: "Vijayvargiya, Zhou, Yerukola, Sap and Neubig (Carnegie Mellon University)"
published: "2025-02-18, revised 2026-02-21"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Finding the gaps"
when: "Decide what a coding agent should look up for itself and what it should ask the user"
---
# Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering

**Use when:** coding drafts that leave out details, where the agent can reach the user. Also for choosing which questions to put to the user before writing the prompt.

## Rules
- Tell the agent plainly that it may ask, and when. Without an explicit instruction, models almost never asked, even when most of the detail was missing. [4.2]
- Word it firmly: say that success depends on having the details, and that the agent should ask about any gap and skip questions only when nothing is missing. Claude Sonnet 4 told complete from incomplete tasks 89% of the time with this wording. It managed 74% with a neutral invitation, and the same with a milder instruction to check first. [4.2, Table 2; A.5]
- Test the wording on the model that will run it. Claude Sonnet 3.5 did best with the milder instruction, DeepSeek-V2 got worse as the wording got stronger, and Qwen 3 Coder never asked. [4.2, Table 2]
- Have the agent explore the code first, then ask only what the code cannot tell it. The Claude Sonnet models that worked this way learned about as much as others from fewer questions. [5.3]
- Ask about expected behaviour and how it fails. Skip implementation details, which the user may not know and the code often shows. [5.3]
- Make each question specific to this task. General questions, such as whether a workaround exists, brought back very little. [5.3]
- Keep the list short. Claude Sonnet 4 asked about 4 questions and Qwen 3 Coder about 6, with similar success. [5.2]
- Name the files to change if the user knows them. This raised success for five of six models, though newer models gained less and Qwen 3 Coder did worse. [3.3, Table 1]

## Watch out
- Tested on Claude Sonnet 3.5, Sonnet 4 and Haiku 3.5, Llama 3.1 70B, DeepSeek-V2 and Qwen 3 Coder. All are older than the models in use now, so check how readily a current model asks.
- When made to ask, Claude Sonnet 4 reached 89% of its score on complete tasks. Asking recovered much of the loss, never all of it.
- The user was played by GPT-4o, which held the full issue and answered willingly. The vague issues were written by a model and were vaguer than most real ones.
- Whether models noticed a gap was measured only in the first three turns.
