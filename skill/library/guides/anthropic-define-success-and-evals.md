---
title: "Define success criteria and build evaluations"
url: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
fetch_url: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Defining and checking \"done\""
when: "Giving a draft a measurable finish line, or writing a prompt that grades, scores or tests other output"
---
# Define success criteria and build evaluations

**Use when:** Giving a draft a measurable finish line, or writing a prompt that grades, scores or tests other output.

## Rules
- Replace "good" with the exact thing that must be right, such as accurate sentiment labels. [Define your success criteria]
- Attach a number or a defined scale to each criterion. Even safety can be counted: a maximum share of flagged outputs over a stated number of trials. [Define your success criteria]
- Set targets from a baseline, a benchmark or expert knowledge, so they are reachable. [Define your success criteria]
- Pick criteria that matter for this use. Citation accuracy matters for a medical app and less for a casual chatbot. [Define your success criteria]
- Cover several dimensions where they apply: task accuracy, consistency, relevance, tone, privacy, use of context, speed and cost. [Common success criteria]
- Define loaded words used in a criterion, such as what counts as a serious error. [Common success criteria]
- Ask the user for edge cases: missing or irrelevant input, overlong input, hostile input, and cases where people would disagree. [Eval design principles]
- Prefer checks a script can run (exact match, key phrase present). Use a model as judge when the call needs judgment. [Grade your evaluations]
- In a grading prompt, write a detailed rubric with hard rules, such as a required phrase in the first sentence or the answer fails. [Tips for LLM-based grading]
- Make the grader return a fixed verdict: correct or incorrect, or a 1 to 5 score with the ends described. [Tips for LLM-based grading]
- Use several rubrics if one criterion has several sides. [Tips for LLM-based grading]
- Have Claude generate more test cases from a small seed set. [Example evals]
- Keep some test cases aside while you refine the prompt, and run the final version on them. [Introduction]
- Where possible, grade with a different model from the one that wrote the output. [Example evals]

## Watch out
- The page prefers many automatically graded cases over a few hand-graded ones. That is advice for evaluating an application, not for a one-off prompt.
- It recommends a grader with thinking on. That is a setting; do not ask the grader to write out its reasoning.
- Test a model-based grader for reliability before scaling it.
