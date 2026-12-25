---
title: "Choose a permission mode"
url: https://code.claude.com/docs/en/permission-modes
fetch_url: https://code.claude.com/docs/en/permission-modes.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Word limits and approvals in drafts that touch pushes, deploys, deletes, secrets, shared systems or outside services, or that want a plan first"
---
# Choose a permission mode

**Use when:** the draft touches git pushes, deploys, deletes, secrets, shared systems or outside services, sets limits on what Claude may do, or asks for a plan first.

## Rules
- State boundaries plainly, such as no push or no deploy before review. In auto mode the classifier blocks matching actions that it reviews, even ones it would allow by default. Edits to files in the working directory are usually approved without that review, so protect a file with a deny rule. [Boundaries you state in conversation; How auto mode evaluates actions]
- Do not write a limit that is meant to lift itself, such as "no deploy until the tests pass", and expect the run to go on. The block stays until the user lifts it in a later message. Claude deciding that the condition is met does not count. [Boundaries you state in conversation]
- To permit a risky action, name the action and the detail that makes it risky, such as the branch for a force push. Naming only the verb may leave the block in place. [Approvals you state in conversation]
- Say so if an approval is standing. Otherwise it covers one destructive action. [Approvals you state in conversation]
- Name the exact target for anything external: the remote, the repository, the service and the recipient. Pull requests to other repositories, new push remotes, and links that carry the content to a public sharing service are blocked unless the user named them. [What the classifier blocks by default]
- Name the exact path or resource to delete. A recursive delete through a variable with no visible value is blocked, and so is a wildcard delete in a shared temp folder. [What the classifier blocks by default]
- If sensitive details may go into a PR, issue or message, say which details and for whom. [What the classifier blocks by default]
- If the user wants to be asked before Claude decides something, write that in the prompt. Auto mode nudges Claude to continue without clarifying questions, but it still asks when the prompt relies on it. [Eliminate permission prompts with auto mode]
- For a plan first, start in plan mode or prefix the prompt with `/plan`, and also write that nothing should be edited yet. [Analyze before you edit with plan mode; Plan in a sidebar]
- Expect production deploys, migrations, force pushes, merging a pull request nobody approved and infrastructure destroy commands to be blocked by default. If the draft includes one, find out whether the user approves it and for which target, then write that approval in. [What the classifier blocks by default; Approvals you state in conversation]

## Watch out
- Boundaries in chat are not stored as rules and can be lost in compaction. Recommend a deny rule for anything that matters. [Boundaries you state in conversation]
- Interactive terminal and VS Code sessions start in auto mode from v2.1.283. `claude -p` and SDK runs start in Manual unless a mode is set. [Which mode a session starts in]
- In sessions where `/plan` opens a sidebar, `/plan` does not enter plan mode and Claude can still edit. Start with `--permission-mode plan` there. [Plan in a sidebar]
- In plan mode, shell commands can still change files. [Analyze before you edit with plan mode]
- Some blocks cannot be cleared by anything the user writes. The user must leave auto mode and approve the prompt. [Approvals you state in conversation]
- By default auto mode allows pushes to the current repository, including its default branch. If the user does not want that, say so. [What the classifier blocks by default]
