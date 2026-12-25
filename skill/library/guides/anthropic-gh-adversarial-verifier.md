---
title: "Adversarial Verifier Prompts - Math Olympiad"
url: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/math-olympiad/skills/math-olympiad/references/adversarial_prompts.md
fetch_url: https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/math-olympiad/skills/math-olympiad/references/adversarial_prompts.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Research, analysis and writing"
when: "Ask a second agent to check a proof, argument or analysis where a confident wrong answer is costly"
---
# Adversarial Verifier Prompts - Math Olympiad

**Use when:** asking a second agent to check a proof, argument or analysis where a confident wrong answer is costly.

## Rules
- Tell the checker to try to break the work, not to grade it. Say the author is strong and made one subtle error. [Prompt 1]
- Give it only the problem and the cleaned final answer. The author's reasoning makes a checker agree. [SKILL.md, Clean the solution]
- Do not tell it what other checkers said. [Verifier isolation]
- Name specific failure types: a step that does not follow, an unmet condition, a claim false in a small case, circular reasoning, a gloss at the hardest step. [Reasons to REFUTE]
- Have it list 2-3 readings of the task and say which one was answered. An easier reading is a common hidden error. [Prompt 5]
- Tell it to press hardest where it cannot quite follow, and to distrust "clearly" and "obviously". [Prompts 1, 6]
- Allow a pass, but ask which step it tried hardest to break and why it held. [Prompt 1]
- Use fixed verdicts (correct, incorrect, gap) with confidence and the exact location. [Output format]
- If a step rests on a general claim that is shown to be false, make the reviser say either what makes this case true or where it fails; "looks fine" is not an option. For other flaws, ask for a fix or an admission that the approach fails. [Prompt 7; SKILL.md, Revise]
- Permit "no confident solution" with what was tried and proven. [SKILL.md, Calibrated abstention]

## Watch out
- Written for competition maths with no tools. Other uses of these rules are an inference, not tested by the source.
- It cites outside results (self-checked success of 85.7% falling below 5% under human grading) that were not verified here.
- Several independent passes per item are costly. Keep this for high-stakes answers.
