---
title: "Spec Kit: the specify command template"
url: https://github.com/github/spec-kit/blob/main/templates/commands/specify.md
fetch_url: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md
publisher: "GitHub (Spec Kit)"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Finding the gaps"
when: "Turning a one-line feature idea into a full specification, and deciding which gaps to ask about and which to fill with a stated default"
---
# Spec Kit: the specify command template

**Use when:** Turning a one-line feature idea into a full specification, and deciding which gaps to ask about and which to fill with a stated default.

## Rules
- Pull out four things first: who acts, what they do, what data is involved, and what limits apply. [Outline, step 6]
- Ask only when all three are true: the choice changes scope or user experience, several readings lead to different results, and no sensible default exists. [Outline, step 6; For AI Generation]
- Cap open questions at three. Fill the rest with an informed guess and write it in an Assumptions section. [Outline, step 6; For AI Generation]
- Rank questions by impact: scope, then security and privacy, then user experience, then technical details. [Outline, step 6]
- Do not ask about things with a normal default for the project type, such as error handling style, data retention or the usual login method. [Examples of reasonable defaults]
- Check three areas for gaps first: what is in and out of scope, user types and permissions, and security or compliance needs. Ask about them only if no sensible default exists. [For AI Generation]
- Offer suggested answers with what each one means for the feature, plus a custom option. Show all the questions together. [Outline, step 8]
- In a requirements document, describe what users need and why. Leave out the tech stack, APIs and code structure. [Quick Guidelines]
- Write each requirement so a tester could check it. Rewrite any that fail that test. [For AI Generation]
- Make success criteria measurable, about the user, and checkable without knowing the implementation. "Users can complete checkout in under 3 minutes" passes. [Success Criteria Guidelines]
- Cover the main user flows, edge cases, scope limits, dependencies and assumptions before calling the spec finished. [Outline, step 8]
- Delete sections that do not apply. Do not leave them as "N/A". [Section Requirements]
- Set a retry limit on self-review. The template allows three passes, then reports what is still failing. [Outline, step 8]

## Watch out
- The "no technical details" rule is for the specification step only. Spec Kit puts the stack in a later plan. A direct coding prompt should still name required tools and versions.
- The project's own essay, spec-driven.md, says to mark every ambiguity and not guess. This template is the working version and allows guesses with a cap of three questions.
- Hooks, folder names and checklists here belong to the Spec Kit tool.
