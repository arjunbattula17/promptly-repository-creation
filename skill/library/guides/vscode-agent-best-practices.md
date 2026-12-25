---
title: "Best practices for using AI in VS Code"
url: https://code.visualstudio.com/docs/agents/best-practices
fetch_url: https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/best-practices.md
publisher: "Microsoft (Visual Studio Code)"
published: "2026-12-15"
read: 2026-12-25
scope: general
license: "CC-BY-3.0-US"
group: "Coding in a repo"
when: "Rewriting any vague coding request so the agent knows what to change, where, and how to prove it worked"
---
# Best practices for using AI in VS Code

**Use when:** Rewriting any vague coding request so the agent knows what to change, where, and how to prove it worked.

## Rules
- Name the goal, the target scope and the check that confirms the result. The page says leaving one out makes the AI guess. [Write effective prompts]
- Include test cases, expected results or acceptance criteria so the agent can check itself. The page calls this "one of the highest-leverage things you can do". [Write effective prompts]
- Give exact test values where you can: the allowed case, the first rejected case, and the recovery case. [Write effective prompts]
- State language, framework and library, and show example inputs with outputs. [Write effective prompts]
- Say what must stay the same, such as existing error messages or layout. [Write effective prompts]
- For a failure, ask for the root cause without edits first, then a proposed fix. [Write effective prompts]
- For a layout change, name the screen width and ask for a check at mobile and desktop sizes. [Write effective prompts]
- For a question about the code, ask for the entry points and files as evidence, and say not to edit. [Write effective prompts]
- If the task is unclear, tell the agent to ask questions before it starts. [Write effective prompts]
- For a change across several files, go in order: explore, plan, implement, review. [Plan first, then implement]
- Start with one bounded task that has a result you can observe. [Apply the workflow to your project]
- Ask the agent to follow the current patterns in the code and to summarize what it verified. [Apply the workflow to your project]
- Ask for a guard against near-miss changes: no weakened or skipped tests, no unrequested edits, no unverified library calls, and handling for empty input and failed calls. [Watch for almost-right changes]
- After two or three corrections that miss, stop correcting. Narrow the task and start a fresh session. [Know when to edit manually]
- Leave out passwords and other sensitive data. [Review and verify AI output]

## Watch out
- Written for GitHub Copilot in VS Code. Typing "#file" to attach a file is VS Code syntax. In Claude Code, use a path or "@path".
- The page says to make a tiny edit yourself when you already know it, and not to delegate login, billing or irreversible migration work without a reliable check.
- No measurements are given.
