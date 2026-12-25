---
title: "Building a C compiler with a team of parallel Claudes"
url: https://www.anthropic.com/research/building-c-compiler
fetch_url: https://www.anthropic.com/research/building-c-compiler
publisher: "Anthropic"
published: "Feb 5, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write prompts for long unattended coding runs or several agents sharing one codebase"
---
# Building a C compiler with a team of parallel Claudes

**Use when:** writing prompts for long unattended coding runs or several agents sharing one codebase

## Rules
- Put most effort into the check, not the instructions. Claude will solve whatever the tests measure, so a flawed test sends it after the wrong problem. [Write extremely high-quality tests]
- State the end goal and firm constraints, then leave the method open. The author named a few design requirements and gave no detail on how to meet them. [Stress testing the limits]
- Ask the agent to break the work into small pieces, track what it is doing and choose the next piece itself. [Enabling long-running Claudes]
- Require that new work does not break what already passes, and back it with an automatic check. Late in the project, new features often broke old ones. [Write extremely high-quality tests]
- Ask for a README and progress files that are updated often. Each fresh session starts with no context. [Put yourself in Claude's shoes]
- Ask for a running note of failed approaches and remaining tasks when stuck on a bug. [Running Claude in parallel]
- Ask for short test output: a few lines on screen, full detail in a log file, errors marked so a search finds them, and totals already computed. [Put yourself in Claude's shoes]
- Provide a fast mode that runs a small sample. Claude cannot sense time and may spend hours on full test runs. [Put yourself in Claude's shoes]
- Split parallel work so each agent has a different failing test or project. [Make parallelism easy]
- If the job is one giant task, find a way to divide it first. All 16 agents hit the same kernel bug and overwrote each other until a trusted compiler was used to isolate files. [Make parallelism easy]
- Have agents claim a task before starting, for example with a lock file, so two do not take the same one. [Running Claude in parallel]
- Give some agents standing roles: merge duplicate code, improve speed, critique the design, keep docs current. [Multiple agent roles]

## Watch out
- A research prototype: nearly 2,000 Claude Code sessions, 16 agents and just under $20,000, with Opus 4.6. The author used no orchestrating agent. [Introduction; Evaluation]
- The compiler had real limits, and new fixes often broke old features near the end. [Evaluation]
- The author warns that passing tests rarely means the job is done, and ran this only in a container. [Enabling long-running Claudes; Looking forward]
