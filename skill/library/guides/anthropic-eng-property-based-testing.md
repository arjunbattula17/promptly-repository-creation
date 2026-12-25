---
title: "Finding bugs with Claude and property-based testing"
url: https://www.anthropic.com/research/property-based-testing
fetch_url: https://www.anthropic.com/research/property-based-testing
publisher: "Anthropic"
published: "Jan 14, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Ask for tests or a bug hunt in existing code, where false alarms would waste time"
---
# Finding bugs with Claude and property-based testing

**Use when:** asking for tests or a bug hunt in existing code, where false alarms would waste time

## Rules
- Ask for properties that should hold for all inputs, not only example cases. One such property: decoding reverses encoding. [Introduction]
- Tell the agent to take those properties from type annotations, docstrings, names, comments and how the code is called. [Introduction; Our Property-Based Testing Agent]
- Point it at one target: a file, a module or a function. [Our Property-Based Testing Agent]
- Set the order: read the target, propose properties, write tests, run them, reflect, then report. [Our Property-Based Testing Agent]
- When a test fails, ask whether it found a bug or the test is wrong. When it passes, ask whether it checks anything useful. [Our Property-Based Testing Agent]
- Report only bugs it is confident are real, in a set format. [Our Property-Based Testing Agent]
- Follow with a scoring pass against a rubric to rank findings. Valid reports were 56% of a manual sample and 86% of the top scorers. [Evaluating the agent]
- Ask for a to-do list on long, multi-step runs. [Our Property-Based Testing Agent]

## Watch out
- Do not accept the suggested fix without tracing the cause. In the NumPy example the agent's fix was wrong. [Example run]
- Rates are from Claude Opus 4.1. Only 32% of the manual sample was worth reporting. [Evaluating the agent]
- It struggles where the code has subtle or unstated meaning. [Maintainer validation]
