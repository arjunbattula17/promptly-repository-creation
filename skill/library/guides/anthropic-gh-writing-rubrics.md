---
title: "Outcomes: agents that verify their own work"
url: https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/CMA_verify_with_outcome_grader.ipynb
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/managed_agents/CMA_verify_with_outcome_grader.ipynb
publisher: "Anthropic"
published: "2026-05-03 (cookbook registry date)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Defining and checking \"done\""
when: "Define what done means for a deliverable, or have a second agent check a report, brief or other artifact"
---
# Outcomes: agents that verify their own work

**Use when:** defining what done means for a deliverable, or having a second agent check a report, brief or other artifact.

## Rules
- Write down before the work starts the feedback you would otherwise give after the first draft. [Introduction]
- Make the checking criteria more specific than the task. Checking that a brief "covers demand charges" passes on any paragraph; requiring "a $/kW figure or a % of operating cost" does not. [Section 3]
- Demand proof for a pass: a page opened, a formula traced, a file and line. Without it, graders approve almost everything. [Section 3]
- Define what counts as proof, not the exact command to run, which may be missing and fail silently. [Section 3]
- Name the shortcuts and rule them out, such as mirrors or search snippets in place of the cited page. [Section 3]
- Say which kind of source is acceptable. The sample rubric required the company filing itself and so rejected a press release hosted on the same site. [What just happened]
- Fix the feedback format: one score line, then one bullet per failure with what is wrong and what to do. [Section 3]
- Tell the checker what to ignore: style nits, old problems, extra scope. [Section 3]
- Keep the two texts apart: the task says what to make, the rubric says how to check it. They must agree on file location and format. [Section 3]
- Use a checker with a fresh context that sees only the rubric and the artifact. A writer grading itself reports a pass when it believes it passed. [Section 3]
- For cited work, ask for short word-for-word quotes with each source, so claims can be checked. [Section 2]
- No rubric yet? Give Claude a known-good example, have it say why it is good, and turn that into criteria. [Section 3]
- Cap the rounds. If the same failure returns each time, the feedback is not usable. [Section 3]

## Watch out
- The grading loop is a feature of Claude Managed Agents (beta), and the code now defaults to Claude Sonnet 5.5. The rubric advice carries over to Claude Code, but the automatic loop does not.
- The result shown (three passes to 7 of 7) is one run from the original version, with no model named; the notebook says yours will likely differ.
- Best for exhaustive, detail-heavy work. Subjective quality works only if the rubric pins down the bar.
- On Opus 5.6 do not add an independent checker to every task; see anthropic-gh-opus-5-6-behavior.
