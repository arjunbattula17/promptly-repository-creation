---
title: "Long-running Claude for scientific computing"
url: https://www.anthropic.com/research/long-running-claude
fetch_url: https://www.anthropic.com/research/long-running-claude
publisher: "Anthropic"
published: "Mar 23, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write a CLAUDE.md or prompt for a multi-day technical project such as reimplementing a solver, porting old code or debugging against a reference"
---
# Long-running Claude for scientific computing

**Use when:** writing a CLAUDE.md or prompt for a multi-day technical project, such as reimplementing a solver, porting old code or debugging against a reference

## Rules
- Choose work that is well scoped, has clear success criteria and needs only occasional oversight. [The premise]
- Spend most of your time on the instructions: the deliverables, the relevant context and the design decisions. Work them out with Claude until the plan looks right. [Draft a plan and iterate locally]
- Give a numeric target and say why it is right. The example asked for 0.1% agreement with a reference code because the two standard codes agree at about that level. [Draft a plan and iterate locally]
- Give a way to know if progress is real: a reference implementation, a measurable objective or an existing test suite. [The test oracle]
- Put lasting instructions in CLAUDE.md, and let Claude update them as it learns. [Draft a plan and iterate locally]
- Ask for a progress file with current status, finished tasks, accuracy at checkpoints and known limits. [Memory across sessions]
- Have it record failed approaches and why they failed. Without this, later sessions repeat them. [Memory across sessions]
- Ask for new tests as the work grows, and for tests to run before every commit. [The test oracle; Git as coordination]
- Ask for a commit and push after each meaningful unit of work, and never a commit that breaks passing tests. [Git as coordination]
- Say which range the tests must cover. The agent tested a single parameter point for a while and missed bugs. [The result]
- For tightly linked work where an early error shifts everything after it, use one agent in sequence with subagents as needed, not many in parallel. [The premise]
- If the agent tends to stop early, use a loop that asks whether the success criterion is really met, with a maximum number of rounds. [The execution loop]

## Watch out
- Based on one project with Claude Opus 4.6. The solver was not production-grade and missed acceptable accuracy in some regimes. [The result]
- The post expects models to need less of this scaffolding over time. [The execution loop]
