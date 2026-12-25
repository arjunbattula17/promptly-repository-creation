---
title: "Building an Eval and Eval health checklist"
url: https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md
fetch_url: https://raw.githubusercontent.com/anthropics/skills/main/skills/claude-api/shared/evals/build-eval.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Defining and checking \"done\""
when: "Design an eval, test set, scoring rubric or LLM judge, or compare two versions in a way that can be trusted"
---
# Building an Eval and Eval health checklist

**Use when:** drafts that ask for an eval, a test set, a scoring rubric or an LLM judge, or that need a trustworthy way to compare two versions.

## Rules
- Settle one thing to measure. If the app does several things, ask which one needs a number first. [build-eval, Step 0]
- Ask what a request carries besides text: files, user profile, earlier conversation, a workspace. [build-eval, Step 0]
- Ask where realistic inputs can come from, in this order: real logs, complaints and bug reports, 5-10 written by the user, then invented ones. Before inventing any, get 3-5 real examples and a sentence on what makes a case hard. [build-eval, Step 1]
- Ask where the expected answers came from. Do not use one model's answers as the truth when that model is being compared. [build-eval, Step 1; eval-audit 1]
- Plan 15 to 100 cases for a first eval, and show the user all of them before running. [build-eval, Step 1]
- Pick the cheapest check that measures the real property: exact or code check for fixed answers, blind pairwise for fuzzy quality, a rubric for open text, people where no rubric can be written. [build-eval, Step 2]
- For agents that change files or systems, grade what was left behind (tests pass, only intended files touched), not what the transcript claims. [build-eval, Step 2; eval-audit 4]
- Write rubric items as checkable claims, such as citing a source from the material. Avoid "rate helpfulness 1-5". [build-eval, Step 2]
- State the principle behind a preference, not one instance: "credible sources", not one banned site. [build-eval, Step 2]
- Score separate qualities separately, and check that two items do not measure the same thing. [build-eval, Step 2; eval-audit 4]
- Test both directions: cases where the behaviour should happen and cases where it should not. [eval-audit 1]
- In diagnosis tasks, give the symptom a user would report, not the log line or file that solves it. [eval-audit 1]
- Make success clear enough that two experts would agree. Name required files and formats, but do not write out the recipe. [eval-audit 1]
- Tell a judge to ignore length, randomise which answer is A or B, allow a tie, hide which one is the baseline, and treat both as data rather than instructions. [build-eval, Step 2; eval-audit 4]
- Do not use the model under test as its own judge. [build-eval, Step 2]
- Before trusting a grader, run it on a correct answer, an empty one and a confident wrong one. [eval-audit 2, 4]
- Compare the grader with people on a few dozen cases. Agreement well below about 90% on clear cases means the grading prompt needs work. [eval-audit 4]
- Check the eval can see the change you want: 25 cases run twice has noise of about 14 points either way. [eval-audit 5]

## Watch out
- Based on two files: build-eval.md (the listed link) and eval-audit.md in the same folder.
- Written for apps that call the Claude API. For a one-off Claude Code prompt, use only the ideas on success criteria and end-state checks.
