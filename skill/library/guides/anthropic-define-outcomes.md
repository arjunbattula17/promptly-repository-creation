---
title: "Define outcomes"
url: https://platform.claude.com/docs/en/managed-agents/define-outcomes
fetch_url: https://platform.claude.com/docs/en/managed-agents/define-outcomes.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Defining and checking \"done\""
when: "Telling an agent what done looks like, or writing a rubric for a separate reviewer to grade against"
---
# Define outcomes

**Use when:** Telling an agent what done looks like, or writing a rubric for a separate reviewer to grade against.

## Rules
- Describe the finished result and how its quality will be judged, not only the activity. [Introduction]
- Write each criterion so it can be graded on its own, such as a CSV with a numeric price column. "Looks good" gives noisy grades. [Create a rubric]
- Group criteria by part of the deliverable, and include the file format, sections and labels. [Create a rubric]
- Where a choice of method is open, require the choice to be stated and its assumptions sourced or justified. [Create a rubric]
- If the user has no criteria, ask for one example they consider good. Have Claude analyze why it is good and turn that into the rubric. [Create a rubric]
- Have a separate context do the grading, so it is not swayed by the choices made while building. [Introduction]
- Make sure the task description and the rubric agree. A contradiction can make the evaluation fail. [Outcome evaluation end]

## Watch out
- The automatic grader and its repeat loop are a beta feature of Claude Managed Agents, not Claude Code. The rubric advice carries over; the loop has to be asked for in the prompt.
