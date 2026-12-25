---
title: "Spec Kit: the analyze command template"
url: https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md
fetch_url: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md
publisher: "GitHub (Spec Kit)"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Finding the gaps"
when: "Reviewing a long prompt, or a spec with its plan and task list, for contradictions, duplicates and requirements nobody will act on"
---
# Spec Kit: the analyze command template

**Use when:** Reviewing a long prompt, or a spec with its plan and task list, for contradictions, duplicates and requirements nobody will act on.

## Rules
- Look for duplicates: merge near-identical requirements and keep the clearer wording. [4A. Duplication Detection]
- Look for vagueness: words like fast, scalable, secure, intuitive or robust with no measure, and leftover TODO or placeholder text. [4B. Ambiguity Detection]
- Look for thin requirements: a verb with no object, or an action with no measurable outcome. [4C. Underspecification]
- Look for references to files or parts that are not defined anywhere. [4C. Underspecification]
- Match every requirement to at least one task and every task to a requirement. Report whatever is left over on either side. [4E. Coverage Gaps]
- Look for one thing called by two names, and for steps listed before the steps they depend on. [4F. Inconsistency]
- Look for direct conflicts, such as two different frameworks for the same job. [4F. Inconsistency]
- Rank findings by harm. Broken project rules and uncovered core requirements come first, wording comes last. [5. Severity Assignment]
- Treat the project's stated must-follow rules as fixed. Change the draft to fit them. [Operating Constraints]
- When you write a review prompt, make it read-only, cap the number of findings, and ask permission before any edits. [Operating Constraints; 4. Detection Passes; 8. Offer Remediation]
- Tell the reviewer to report missing sections as missing, not to invent them, and to say plainly when nothing is wrong. [Analysis Guidelines]

## Watch out
- Built for Spec Kit's own files (spec.md, plan.md, tasks.md). The checks carry over to other drafts, but the severity table and 50-finding cap are this tool's settings.
