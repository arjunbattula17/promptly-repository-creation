---
title: "Best practices for using GitHub Copilot to work on tasks"
url: https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results
fetch_url: https://raw.githubusercontent.com/github/docs/main/content/copilot/tutorials/cloud-agent/get-the-best-results.md
publisher: "GitHub"
published: "not shown"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Coding in a repo"
when: "Turning a rough ticket or issue into a task an agent can finish on its own, and deciding whether it is ready to hand over"
---
# Best practices for using GitHub Copilot to work on tasks

**Use when:** Turning a rough ticket or issue into a task an agent can finish on its own, and deciding whether it is ready to hand over.

## Rules
- Include three things: the problem or work required, complete acceptance criteria, and directions on which files need to change. [Making sure your issues are well-scoped]
- Answer side questions in the acceptance criteria, for example whether unit tests are expected. [Making sure your issues are well-scoped]
- Read an issue as if it were the prompt before assigning it. If it would not work as a prompt, rewrite it. [Making sure your issues are well-scoped]
- Do not hold up a draft over exact file paths. The page notes the agent can often find the right code by searching. [Making sure your issues are well-scoped]
- Good first handoffs: bug fixes, interface tweaks, test coverage, documentation, accessibility and technical debt. [Choosing the right type of tasks]
- Treat these as signs to narrow the task, ask first, or keep a person in charge: cross-repository refactors, deep domain knowledge, heavy business logic, production-critical work, security or personal data, and incident response. [Choosing the right type of tasks]
- If the requirements are open-ended or uncertain, ask for research or a plan first instead of a finished change. [Choosing the right type of tasks; Researching, planning, and iterating]
- If the person wants to learn from the work, ask before drafting a hand-off. The page lists learning tasks among those they may choose to do themselves. [Choosing the right type of tasks]
- Ask for research, a plan, or changes on a branch before a pull request when the approach needs agreement. [Researching, planning, and iterating]
- Tell the agent how to build, test and check its own work. GitHub says this makes a mergeable result more likely. [Adding custom instructions to your repository]
- Put rules that apply only to some files in a path-specific instruction file, so they load only for matching files. [Path-specific instructions]
- Send review feedback as one batch, because the agent starts on each comment as soon as it arrives. [Using comments to iterate on a pull request]

## Watch out
- The page says you may choose to keep the cautioned tasks, including unclear ones, for yourself. Narrowing them or asking for a plan first is this library's reading. No limits were measured.
- Comment batching, setup files and pull request behavior are specific to GitHub Copilot.
