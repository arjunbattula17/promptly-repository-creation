---
title: "Computer use tool"
url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
fetch_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Interfaces and visual work"
when: "Writing prompts that have Claude click, type or test in a desktop app or browser through screenshots"
---
# Computer use tool

**Use when:** Writing prompts that have Claude click, type or test in a desktop app or browser through screenshots.

## Rules
- Give a well-defined task with explicit instructions for each step. [Optimize model performance with prompting]
- Ask for a screenshot after each step, one sentence on whether it worked, and a retry if it did not. Claude sometimes assumes an action succeeded. [Optimize model performance with prompting]
- Describe targets by look and position, such as the blue button at the bottom right. [Diagnose click issues]
- Suggest keyboard shortcuts for dropdowns, scrollbars and pages that will not scroll. [Optimize model performance with prompting; Limitations]
- Ask about a specific region when small text matters, so Claude zooms in. [Optimize model performance with prompting]
- For repeated tasks, include example screenshots and actions from a successful run. [Optimize model performance with prompting]
- Require confirmation for real-world consequences: payments, agreeing to terms, accepting cookies. [Security considerations]
- Limit the sites it may visit, and keep sensitive data and logins out unless the task needs them. [Security considerations]
- Put known trouble spots in the prompt as explicit tips. [Optimize model performance with prompting]
- For work over several sessions, run an end-to-end check at the start of each one. [Optimize model performance with prompting]

## Watch out
- Text on a web page or in an image can override your instructions. Prompt wording alone does not prevent this.
- For API callers, putting the instruction before the screenshot improves click accuracy. The vision page gives the opposite order for general image questions.
- The page covers the API tool, not the browser and desktop tools in Claude products. Reliability is lower in niche apps and across several apps at once.
