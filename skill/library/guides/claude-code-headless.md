---
title: "Run Claude Code programmatically"
url: https://code.claude.com/docs/en/headless
fetch_url: https://code.claude.com/docs/en/headless.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Prepare a prompt that will run through claude -p, CI or a script where nobody can answer questions"
---
# Run Claude Code programmatically

**Use when:** the finished prompt will run through `claude -p`, CI, a build script or another job where nobody can answer.

## Rules
- Leave no open questions in the prompt. In unattended runs with permission prompts turned off, the tool for asking the user is removed. State the choice, or what to do when the choice is unclear. [Turn off permission prompts in unattended runs]
- Name the commands the task needs, so the matching tools can be allowed. In a Manual mode run, a call that needs approval is denied unless something approves it. [Auto-approve tools]
- For output that another program reads, state the exact line format and say to return nothing else. [Add Claude to a build script]
- If the caller needs fixed fields, use `--output-format json` with `--json-schema`, not a prose description of JSON. [Get structured output]
- Pipe small inputs such as a log or diff, so Claude does not need shell permission to fetch them. Above 10MB, write a file and give its path in the prompt. [Pipe data through Claude; Add Claude to a build script]
- With `--bare`, put project rules in the prompt or in `--append-system-prompt`. CLAUDE.md, skills, hooks and auto memory are not loaded. Do not ask for background commands or background subagents there, because they are off. [Start faster with bare mode]
- Put a lasting role or review lens in `--append-system-prompt` and keep the task in the prompt. This adds to Claude Code's default behavior; `--system-prompt` replaces it. [Customize the system prompt]
- To run a skill, start the prompt with `/skill-name`. [Create a commit]
- To build on an earlier run, send a follow-up with `--continue` or `--resume`. It keeps the conversation, so the follow-up can be short. [Continue conversations]

## Watch out
- These rules apply to `claude -p` and the Agent SDK, not to an interactive session. [introduction]
- Since Claude Code v2.1.302, `-p` runs start in Manual mode when no permission mode is set. [Auto-approve tools]
- Background subagents and workflows are stopped 10 minutes after Claude's last turn by default, and partial results are lost. Avoid prompts that depend on longer background agents, or raise the cap. [Background tasks at exit]
- The docs say `--bare` is recommended for scripted calls that need no hooks and will become the default for `-p`. [Start faster with bare mode]
