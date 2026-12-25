---
title: "The AI-native SDLC playbook"
url: https://claude.com/resources/articles/the-ai-native-sdlc-playbook
fetch_url: https://claude.com/resources/articles/the-ai-native-sdlc-playbook
publisher: "Anthropic"
published: "2026-08-21"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Shape feature drafts that need an intent, spec or plan before code, bug fixes that need an honest test, and code review instructions"
---
# The AI-native SDLC playbook

**Use when:** feature drafts that need a written intent, spec or plan before code, bug fixes that need an honest test, and code review instructions.

## Rules
- Capture the request in the user's own words under five headings: problem, proposed outcome, affected users and systems, constraints, open questions. [Plan: Capture as intent.md]
- Ask what an analyst would ask: scope, users, constraints, what success looks like, and what is out of scope. [Plan]
- When asking for a spec, name the policies that apply and ask for areas of concern to be flagged, above all where two policies conflict. [Design]
- Ask for a plan that names the files that change, the order of work, the risks and the tests that prove it. [Build: plan mode]
- Question the plan: what could this break, which step is riskiest, what options were rejected. It is ready when an engineer who never saw the conversation could build from it. [Build: plan mode]
- If the work departs from the plan, have the plan updated in the same commit. [Build: plan mode]
- Make the target measurable: a named test file passes, a screenshot matches the mock, an endpoint returns 200 with the new field. [Test: feedback loop]
- For a bug, have Claude write a failing test first and confirm it fails for the expected reason. Then ask for the fix without editing that test. [Test: feedback loop]
- Require the build, tests and lint to run before work is reported done, with the output shown. [Test: feedback loop]
- Say that a failing test means fixing the code, never skipping, deleting or weakening the test. A hook or a diff check makes this certain. [Test: feedback loop]
- For UI work, give it the mock and a way to take screenshots, and ask it to compare and adjust. Two or three rounds is normal. [Test: feedback loop]
- Have the final check done in a fresh context. A verifier should report what it ran and saw, and fix nothing. [Build: subagents; Test]
- For reviews, name the passes (bugs, security, match to the spec), define what counts as important, cap the minor points and list what to ignore. [Deploy: PR review]
- Split parallel work into tasks that touch different files. Tasks that share files run one after another. [Build: parallel sessions]

## Watch out
- A 40-minute playbook for organizations. It wants an accepted plan before any implementation. Library note: for a small edit, that and the intent and spec files are more than the task needs.
- It says a skill is advisory only. Rules that must hold every time need a hook or permission.
- No measured results are given for the individual practices.
