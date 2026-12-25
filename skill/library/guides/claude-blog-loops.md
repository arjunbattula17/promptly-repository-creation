---
title: "Loop engineering: Getting started with loops"
url: https://claude.com/resources/articles/getting-started-with-loops
fetch_url: https://claude.com/resources/articles/getting-started-with-loops
publisher: "Anthropic"
published: "2026-06-30"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Set a stopping point for long-running, iterative or recurring Claude Code work"
---
# Loop engineering: Getting started with loops

**Use when:** drafts for long-running, iterative or recurring Claude Code work that needs a stopping point.

## Rules
- Pick the simplest form that fits: a normal prompt for short or exploratory work, /goal when done can be checked, /loop or /schedule for recurring work. [Getting started table]
- For /goal, write one condition that can be verified, such as a number of tests passing or a score threshold, and add a cap such as "stop after 5 tries". [Goal-based loop]
- Give Claude a way to see and measure the result, with numbers where possible. [Turn-based loops]
- For UI work, spell out the checks a reviewer would do: open the page, use the changed control, confirm the state change, screenshot before and after, and look for new console errors. Restart from the first check after any fix. [Turn-based loops]
- For recurring work, say what to check, what to do about each finding, and when that run is finished. [Proactive loops]
- Ask for the code to be reviewed by a second agent with fresh context. [Maintaining code quality]
- Pilot on a small slice before a run that could start many agents. [Managing token usage]
- Ask for a script for deterministic steps, not reasoning through them each time. [Managing token usage]
- Match the interval to how often the watched thing changes. [Managing token usage]
- When a result falls short, fix the instruction or check that let it through as well as the result. [Maintaining code quality]

## Watch out
- /goal, /loop and /schedule are Claude Code features. Some parts were labeled research preview when this was written.
- /loop runs on your computer and stops when it is off.
