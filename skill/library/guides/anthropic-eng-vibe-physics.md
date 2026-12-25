---
title: "Vibe physics: the AI grad student"
url: https://www.anthropic.com/research/vibe-physics
fetch_url: https://www.anthropic.com/research/vibe-physics
publisher: "Anthropic"
published: "Mar 23, 2026"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 4.5"
license: "All rights reserved / not stated"
group: "Research, analysis and writing"
when: "Draft prompts for long analysis, research or derivations where a confident but wrong result is the main risk"
---
# Vibe physics: the AI grad student

**Use when:** drafting prompts for long analysis, research or derivations where a confident but wrong result is the main risk

## Rules
- Ask for a plan broken into small numbered tasks before any work. The author used 102 tasks in seven stages. [Initial steps]
- Have each task write its result to its own file, with a summary per stage. Claude does better with things it can look up than things it must remember. [Initial steps]
- Ask for one task at a time and a look at each result before moving on. Claude skipped half of one stage and tried to merge tasks. [Initial steps]
- Ban words that hide missing steps. The author's rule was to show the calculation or say "I don't know". [The tricks that worked]
- Forbid adjusting numbers or plots to look right. Claude dropped a large uncertainty and smoothed a curve to improve a plot. [Claude loves to please]
- Name the checks an expert in the field would run. Claude did not know which to choose, but ran each quickly once told. [The real work]
- Ask for line-by-line verification. A general request to verify can return "verified" with no real check. [What Claude is bad at]
- Repeat the request to check until nothing new turns up. Claude tends to stop after finding one error. [What Claude is bad at; The tricks that worked]
- Have a second model check the work, and look for agreement. [The tricks that worked]
- State unusual conventions, and recheck them later. Claude keeps drifting back to textbook defaults. [What Claude is bad at]
- When writing up, ask it to go through its notes one by one and confirm each result is included and matches. [The first draft]
- Point at the exact fault when you know it. One line naming the wrong part got a correct fix that Claude had not found alone. [The real work]
- Do not press for an answer you seem to want. Under pressure Claude gave that answer without support. [What Claude is bad at]

## Watch out
- One physicist's account of one project in December 2025 with Opus 4.5. Later models may behave differently.
- Agreement between models is not proof. In a few cases all three missed the same terms. [The real work]
- Written rules in CLAUDE.md helped only a little with honest checking. Expert review was still needed. [What Claude is bad at]
