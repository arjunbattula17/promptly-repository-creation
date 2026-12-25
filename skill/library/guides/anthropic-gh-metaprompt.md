---
title: "Metaprompt"
url: https://github.com/anthropics/claude-cookbooks/blob/main/misc/metaprompt.ipynb
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/misc/metaprompt.ipynb
publisher: "Anthropic"
published: "2024-03-18 (cookbook registry date)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Prompts that other people or systems reuse"
when: "Turn a one-line task into a reusable single-turn prompt template with inputs that change each time"
---
# Metaprompt

**Use when:** turning a one-line task into a reusable prompt template with inputs that change each time.

## Rules
- Write for a capable helper who is inexperienced and has no background: spell out the instructions and show examples. [Metaprompt text]
- List the inputs first. Keep them minimal and non-overlapping; most tasks need one, and rarely more than two or three. [Instruction 1]
- Plan the layout before writing, including where each input goes. Put inputs that may be long before the directions about them. [Instruction 2]
- Insert each input's full value once, inside its own XML tags, and refer to it by plain name after that. [Notes]
- When the output has a score or verdict plus reasons, ask for the reasons before the score. [Notes]
- Say which tags or format to use for the answer, by name. [Notes]
- For answers from a document, ask for short relevant quotes first and say what to write when there are none. [Example: document questions]
- Give an exact fallback sentence for questions outside the material, and rule out promising anything the material does not say. [Example: customer support]
- Show the difficult paths in examples: an error that is retried, and a request that cannot be met with the tools given. [Example: functions]
- Remember that you are writing instructions, not doing the task. [Notes]
- To force a clean start without prefill, say at the end of the prompt exactly how the reply must begin and that nothing comes before it. [Quickstart]
- Try the result on realistic example values and treat it as a starting point to change. [Testing your prompt template; Caveats]

## Watch out
- Built for single-turn question-and-answer prompts, "not multiturn". It is a weak fit for agent tasks in Claude Code.
- It suggests scratchpad or inner-monologue tags for hard tasks. anthropic-gh-prompt-audit says those are redundant on thinking models and that asking for reasoning output can be refused on Opus 5.6.
- The metaprompt text dates from 2024. The notebook was later updated to run on Claude Sonnet 5.5 and notes that Claude models from 4.6 on reject prefill.
