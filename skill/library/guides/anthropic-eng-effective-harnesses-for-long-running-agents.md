---
title: "Effective harnesses for long-running agents"
url: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
fetch_url: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
publisher: "Anthropic"
published: "Nov 26, 2025"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write prompts for builds that span several sessions, or where earlier runs stopped half-done or claimed to be finished"
---
# Effective harnesses for long-running agents

**Use when:** writing prompts for builds or projects that span several sessions, or where earlier runs stopped half-done or claimed to be finished

## Rules
- Do not hand over a large build as one line. A high-level request alone led the agent to try everything at once and run out of context mid-feature. [The long-running agent problem]
- Use a different first prompt for setup: a script that starts the app, a progress file and an initial git commit. [The long-running agent problem]
- Have the first session expand the request into a full list of end-to-end behaviors a user could check, all marked as failing. The example app had over 200. [Feature list]
- Write each item as something a person would do and see, with steps to verify it. [Feature list]
- Let later sessions change only the pass or fail status in that list. Say plainly that removing or editing tests is not acceptable. [Feature list]
- Keep the list in JSON. The model was less likely to alter it wrongly than a Markdown file. [Feature list]
- Tell each session to work on one feature only. This was critical to stopping the agent from doing too much. [Incremental progress]
- Require a clean finish: no major bugs, orderly code, a descriptive commit and an updated progress note. [Incremental progress]
- Define "clean" as code fit to merge to the main branch, so the next person need not tidy up first. [The long-running agent problem]
- Begin each session by checking the folder, reading the git log and progress file, then picking the top unfinished item. [Getting up to speed]
- Run a basic end-to-end check before new work, so a broken state is found and fixed first. [Getting up to speed]
- Ask for testing as a real user would, for example with browser automation. Without that, Claude used unit tests or curl and missed features that did not work end to end. [Testing]
- Allow an item to be marked done only after careful testing. [Agent failure modes]

## Watch out
- Tested with Opus 4.5 on the Claude Agent SDK and tuned for full-stack web apps. Use in other fields is a suggestion, not a result. [The long-running agent problem; Future work]
- A later post reports that Opus 4.6 no longer needed the work split into sprints. See harness-design-long-running-apps.
- Browser tools have blind spots. Claude could not see native alert boxes through the Puppeteer MCP, and those features were buggier. [Testing]
