---
title: "Refactor code without changing behavior"
url: https://code.visualstudio.com/docs/agents/guides/refactor-safely
fetch_url: https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/guides/refactor-safely.md
publisher: "Microsoft (Visual Studio Code)"
published: "2026-12-15"
read: 2026-12-25
scope: general
license: "CC-BY-3.0-US"
group: "Coding in a repo"
when: "Drafting a cleanup, reorganizing or \"make this code nicer\" request where nothing visible should change"
---
# Refactor code without changing behavior

**Use when:** Drafting a cleanup, reorganizing or "make this code nicer" request where nothing visible should change.

## Rules
- State the structural goal, the behavior that must stay the same, and what to leave out. [1. Establish a baseline]
- List the behavior to preserve by name: public exports, filters, defaults, styling and error handling. [1. Establish a baseline]
- Run the tests and type checks before any edit and record the result, so old failures are not blamed on the refactor. [1. Establish a baseline]
- Ask for every caller to be checked, and for small differences between them to be flagged. [1. Establish a baseline]
- Warn against merging code that only looks alike. Callers may rely on different defaults or errors. [1. Establish a baseline]
- Forbid side work: no unrelated bug fixes, new dependencies or reformatting of untouched files. [1. Establish a baseline]
- Where tests are missing, add tests of the current behavior first and keep them in a separate change. [2. Close regression test gaps]
- If those tests reveal a bug, report it or fix it separately. [2. Close regression test gaps]
- For a large refactor, work one phase at a time and run targeted tests after each. [3. Refactor with controlled approvals]
- Finish with build, type check, lint and related tests, plus the main user flows in the running app. [4. Verify callers]
- Ask for confirmation that no test was weakened or rewritten to match the new code. [3. Refactor with controlled approvals]

## Watch out
- For a simple rename or extracting one function, the page says editor tools are faster and give the same result every time.
- A reminder in the prompt to format or lint is not guaranteed to happen each time. The page recommends a hook for that.
