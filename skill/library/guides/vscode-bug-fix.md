---
title: "Debug and fix a bug with an agent"
url: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents
fetch_url: https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/guides/fix-a-bug-with-agents.md
publisher: "Microsoft (Visual Studio Code)"
published: "2026-12-15"
read: 2026-12-25
scope: general
license: "CC-BY-3.0-US"
group: "Coding in a repo"
when: "Drafting a bug report or \"fix this error\" prompt, above all when the cause is not known yet"
---
# Debug and fix a bug with an agent

**Use when:** Drafting a bug report or "fix this error" prompt, above all when the cause is not known yet.

## Rules
- Paste the real evidence: error text, stack trace, failing test, log or issue link. A description from memory is weaker. [1. Capture a reproduction]
- State the symptom, the steps that trigger it, and the expected behavior next to the actual behavior. [2. Investigate and form hypotheses]
- Mention what already works, such as "existing tests pass", as the page's sample prompt does. [2. Investigate and form hypotheses]
- Ask for diagnosis before edits when the cause is unknown. The page calls an explanation from reading code alone "a hypothesis, not proof". [2. Investigate and form hypotheses]
- Ask for two or three ranked causes with files and lines, and how to confirm or rule out each. [2. Investigate and form hypotheses]
- If the stack trace or a failing test already proves the exact cause, skip the check of the running program and go straight to the failing test. [3. Inspect live state]
- When the bug depends on live data, settings or timing, ask for a check against the running program. [3. Inspect live state]
- Before the fix, have a test that fails because of the bug. Use an existing one if it already catches it. Confirm it fails for that reason and not because of test setup. [4. Add a failing regression test first]
- Ask for the smallest change that fixes the confirmed cause, and list what must not change: results, return shapes and dependencies. [5. Implement a minimal fix]
- After the fix, run the new test, the related tests and the original steps that showed the bug. [5. Implement a minimal fix]
- Ask for debug logging and temporary changes to be removed. [6. Review the diff]
- Remove keys, tokens and customer data from pasted logs. [1. Capture a reproduction]

## Watch out
- The page walks through these as separate prompts with a person checking each step. For an agent that runs start to finish, put the same steps in one prompt.
- Debugger and test panel steps are VS Code features.
