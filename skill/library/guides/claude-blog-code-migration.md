---
title: "How Anthropic runs large-scale code migrations with Claude Code"
url: https://claude.com/resources/articles/ai-code-migration
fetch_url: https://claude.com/resources/articles/ai-code-migration
publisher: "Anthropic"
published: "2026-07-16"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Plan drafts that port a codebase to another language, framework or runtime"
---
# How Anthropic runs large-scale code migrations with Claude Code

**Use when:** drafts for porting a codebase to another language, framework or runtime.

## Rules
- Before anything else, define a judge that can test old and new code on equal terms. Without one there is no stopping point. [Prerequisites]
- Prove the judge: it must pass on the original and fail on deliberately broken code. [Prerequisites]
- If tests depend on internals that will not port, have them rewritten as external checks, and have another agent confirm the assertions were not weakened. [Prerequisites]
- If there is no test suite, ask for a script that runs real scenarios against both versions and compares results. One project used seven. [Steps 4 to 6]
- Decide up front whether the new code keeps the old structure or is redesigned. That decides whether you need translation tables or a design document. [Step 1]
- Ask for a rulebook first, then a list of places the rules cannot cover, plus a dependency map to order the work. [Step 1]
- If the structure stays the same, try the rules on a few files, improve the rules, and throw the trial output away. For a redesign, have adversarial reviewers attack the design document, then do a disposable end-to-end run. [Step 2]
- Have anything uncertain marked with a TODO and a reason instead of guessed. [Step 3]
- When the same mistake recurs, change the rule and regenerate the affected files. Do not patch by hand. [Step 3]
- Use reviewers in separate contexts who must cite the rule behind each finding, and let the compiler, diff and tests be the referee. [Why AI changes the math; Best practices]
- Define done mechanically, such as the output file existing on disk, so the run can resume. [Best practices]

## Watch out
- Based on Claude Fable 5 and Opus 4.8 with dynamic workflows. The Bun port used about $165,000 of tokens at API prices and had 19 regressions after merge, all since fixed.
- The article itself warns not to follow it blindly. Every migration differs.
