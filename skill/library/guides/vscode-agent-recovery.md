---
title: "Get an agent back on track"
url: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track
fetch_url: https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/guides/get-agent-back-on-track.md
publisher: "Microsoft (Visual Studio Code)"
published: "2026-12-15"
read: 2026-12-25
scope: general
license: "CC-BY-3.0-US"
group: "Coding in a repo"
when: "Rewriting a frustrated follow-up like \"try again\" or \"that is wrong\" into a correction the agent can act on"
---
# Get an agent back on track

**Use when:** Rewriting a frustrated follow-up like "try again" or "that is wrong" into a correction the agent can act on.

## Rules
- Replace "try again" and "fix it" with what was observed, what was expected, the limits of the correction, and how to verify it. [Assess the current state; Send a focused follow-up]
- Say which part of the work was right, so the agent keeps it. [Assess the current state]
- Find the earliest point where the work went wrong and correct that point. [Assess the current state]
- If the original request was unclear, rewrite and resend it with the missing constraint. [Edit an earlier request]
- When the same action keeps failing, forbid repeating it. Ask for the first error, the assumption it disproves, and two different ways forward. [Send a focused follow-up]
- Ask for the exact command that failed and the evidence behind the diagnosis. [Diagnose repeated failures]
- Have the agent check the basics: working directory, dependencies, running services, sign-in and permissions. [Diagnose repeated failures]
- If a dangerous action is under way, say stop, name what must not run, and ask for a list of what already ran and its effects. [Redirect a running request]
- When restarting in a new session, carry over the current state, the decisions already accepted, the constraints and the check. Leave the rest behind. [Start a new session]
- When compacting, list what to keep: decisions, root cause, changed files and test commands. [Compact the current conversation]
- Prevent drift from the start with a task boundary, things that must not change, and acceptance criteria or test commands. [Prevent the agent from drifting]
- Ask for a plan first when the task spans several components or carries real risk. [Prevent the agent from drifting]

## Watch out
- Checkpoints, forks and steering buttons are VS Code features. Undoing files does not undo commands, deployments or messages already sent.
