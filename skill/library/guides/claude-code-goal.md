---
title: "Keep Claude working toward a goal"
url: https://code.claude.com/docs/en/goal
fetch_url: https://code.claude.com/docs/en/goal.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write a /goal condition for a long task with an end state that can be checked, or for a run that should continue without a prompt at each step"
---
# Keep Claude working toward a goal

**Use when:** the draft is a long task with an end state that can be checked, or the user wants Claude to continue without prompting each step.

## Rules
- Offer `/goal <condition>` for substantial work with a verifiable end, such as a migration, a design doc with acceptance criteria, a file size budget or an issue backlog. [introduction]
- Write the condition so that Claude's own output can prove it. The evaluator is a separate model that reads only the conversation. It runs no commands and opens no files. [Write an effective condition]
- Give one measurable end state: a test result, an exit code, a file count or an empty queue. [Write an effective condition]
- State how to prove it, for example which command must exit 0. [Write an effective condition]
- Include what must not change on the way, such as other test files. [Write an effective condition]
- Add a stop clause in turns or time inside the condition, so the run has an end even if the work stalls. [Write an effective condition]
- Do not add a second prompt. Setting the goal starts a turn at once and the condition itself is the instruction. It must therefore make sense as a task. [Set a goal]
- Keep the condition within 4,000 characters. [Write an effective condition]
- Choose the right tool: `/goal` starts the next turn when the last one ends, `/loop` starts it after a time interval, and a Stop hook uses the user's own script or prompt and applies to every session in its scope. [Compare ways to keep a session running]
- Suggest auto mode with it if the run is unattended. A goal does not change permissions, so Manual mode still asks before calls that the settings do not already allow. For a script, `claude -p "/goal <condition>" --permission-mode auto` runs the whole loop in one call. [Set a goal; Run non-interactively]

## Watch out
- Only one goal is active per session, and a new one replaces the old. [Use /goal]
- A goal that ends through its own stop clause may leave work unfinished. Tell the user to read the reason. [When a goal ends at a limit in its condition]
- The evaluator can also judge that a condition can never be met. It then clears the goal and records a failure. [How evaluation works]
- Evaluation is by the small fast model and is billed on top of the main turns. [Evaluation model and cost]
- `/goal` is unavailable where hooks are disabled or the workspace is not trusted. [Requirements]
