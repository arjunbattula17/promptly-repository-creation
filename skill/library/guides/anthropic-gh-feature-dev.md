---
title: "Feature Development command (claude-plugins-official)"
url: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/feature-dev/commands/feature-dev.md
fetch_url: https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/commands/feature-dev.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Finding the gaps"
when: "Ask for a new feature in an existing codebase, mainly when details are missing. Good source of questions to ask"
---
# Feature Development command (claude-plugins-official)

**Use when:** drafts that ask for a new feature in an existing codebase, mainly when details are missing.

## Rules
- If the feature is unclear, ask three things: what problem it solves, what it should do, and any constraints. [Phase 1]
- Read the existing code before asking detailed questions, so the questions are about real gaps. [Core Principles; Phase 3]
- Check these for gaps: edge cases, errors, integration points, scope limits, design preferences, backward compatibility, performance. [Phase 3]
- Ask specific questions in one organised list and wait for the answers before design. [Phase 3]
- If the user says to do whatever is best, give a recommendation and get a clear yes. [Phase 3]
- Ask for two or three approaches (smallest change, cleanest design, a balance) with trade-offs and one recommendation. [Phase 4]
- State whether building may start or needs approval first. [Phase 5]
- Tell it to look for similar features and follow their conventions. [Phases 2, 5]
- Before closing, have the result reviewed for simplicity, bugs and project conventions, and ask which findings to fix now. [Phase 6]
- Ask for a closing summary: what was built, key decisions, files changed, next steps. [Phase 7]

## Watch out
- A heavy seven-phase process with parallel agents and several stops. Use the question list and approval points; skip the rest for small changes.
- The number of pauses suits a person who stays at the keyboard, not an unattended run.
- No results are reported.
