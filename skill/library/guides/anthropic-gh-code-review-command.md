---
title: "Code review command (claude-plugins-official)"
url: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md
fetch_url: https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/code-review/commands/code-review.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Coding in a repo"
when: "Ask Claude to review a pull request or diff and report only what is worth a person's time"
---
# Code review command (claude-plugins-official)

**Use when:** drafts that ask Claude to review a pull request or diff and only report what is worth a person's time.

## Rules
- Say what counts as a finding: code that will not compile or parse, code that is definitely wrong, or a project rule broken that can be quoted exactly. [Step 4]
- List what not to report: issues that were there before, style, things a linter catches, pedantic nitpicks, problems that depend on specific inputs or state, and rules silenced on purpose in the code. [Step 4; False positives list]
- State the scope: only the changed code, and whether context outside the diff may be read. [Step 4]
- Give reviewers the pull request title and description so they know what the author meant. [Step 4]
- Split finding from confirming. Have a separate pass check each reported issue and drop the ones it cannot confirm. [Steps 5-6]
- Say when to stop early: closed, draft, trivial or already reviewed. [Step 1]
- Give the exact sentence to use when nothing is found, so an empty result is a valid result. [Step 7]
- Say whether to post comments or only report here. Posting should need an explicit request. [Step 7]
- One comment per issue. Offer a ready-to-apply fix only if applying it solves the whole problem. [Step 9]
- Apply a CLAUDE.md rule only to files in or under its folder. [Step 4]

## Watch out
- A working command file, not a study; no results are given.
- It filters while finding. Anthropic's own migration guide says Opus 4.7, 4.8 and 5 follow such filters literally and can report fewer real bugs, and suggests reporting everything with confidence and severity first. Choose by goal: low noise or full coverage.
- It assigns Haiku, Sonnet and Opus agents to steps. Those tiers and the four parallel agents raise cost; leave them out for a small change.
