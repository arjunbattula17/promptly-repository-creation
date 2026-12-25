---
title: "Spec Kit: the clarify command template"
url: https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md
fetch_url: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md
publisher: "GitHub (Spec Kit)"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Finding the gaps"
when: "Finding what a draft leaves out and writing clear questions that a person can answer in seconds"
---
# Spec Kit: the clarify command template

**Use when:** Finding what a draft leaves out and writing clear questions that a person can answer in seconds.

## Rules
- Scan the draft area by area and mark each one clear, partial or missing: scope and users, data, user flow, quality targets, outside services, edge cases, constraints, terms, and what counts as done. [Execution steps, 3]
- Flag vague adjectives such as "robust" or "intuitive" that have no number or test attached. [Execution steps, 3]
- Ask only if the answer would change the design, the data, the task breakdown, the tests, the user experience or compliance. [Execution steps, 4]
- Choose questions by impact times uncertainty. Do not spend two on small points while a large one is open. [Execution steps, 4]
- Ask five questions at most in a session. [Execution steps, 4]
- Skip anything already answered, small style preferences, and implementation details that do not block correctness. [Execution steps, 4]
- Make each question answerable by picking from two to five distinct options or by a phrase of five words or fewer. [Execution steps, 4]
- Write a real question that makes sense alone. A topic label or requirement number is not a question. [Execution steps, 5]
- Follow it with one plain sentence on why it matters. [Execution steps, 5]
- Put a recommended answer first, with one or two sentences of reasoning, and let the person accept it with a word. [Execution steps, 5]
- Use everyday words. Explain any technical term in the same sentence. [Execution steps, 5]
- Stop early when the important gaps are closed or the person says to go on. If nothing important is missing, say so and ask nothing. [Execution steps, 5; Behavior rules]
- Work each answer into the part of the draft it affects, and replace the old wording so no contradiction is left. [Execution steps, 6]
- Turn a vague quality word into a number or target once it is answered. [Execution steps, 6]
- List important gaps that are still open when the question limit is reached. [Behavior rules]

## Watch out
- This template asks one question at a time. Spec Kit's specify template shows up to three together. In Claude Code, a single grouped question card is closer to the second.
- The limits of five questions and five words are design choices in this tool, not measured results.
