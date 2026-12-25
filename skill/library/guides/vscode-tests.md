---
title: "Test existing code with AI"
url: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai
fetch_url: https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/guides/test-code-with-ai.md
publisher: "Microsoft (Visual Studio Code)"
published: "2026-12-15"
read: 2026-12-25
scope: general
license: "CC-BY-3.0-US"
group: "Coding in a repo"
when: "Drafting an \"add tests\" request, or a request to sort out failing or flaky tests"
---
# Test existing code with AI

**Use when:** Drafting an "add tests" request, or a request to sort out failing or flaky tests.

## Rules
- Limit the request to one changed area or module. [1. Scope what to test]
- State expected behavior from requirements, tickets or callers. Expectations copied from the code can lock in an existing bug. [1. Scope what to test]
- Attach the source files and one existing test that shows the project's style. [1. Scope what to test]
- Ask for the test cases first, with unclear edge cases and likely bugs flagged. [1. Scope what to test]
- Say what may be faked: network, clock, files and third-party clients. The code being tested must really run. [Handle real-world dependencies]
- Ask for an integration test when the risk is in how parts connect. Five mocks around thin code prove little. [Handle real-world dependencies]
- Keep production code unchanged while tests are added. If a test fails, stop and explain. [2. Add and run the tests]
- Forbid weakened assertions, skipped cases and new dependencies. Ask for pass, fail and skip counts. [2. Add and run the tests]
- Sort each failure into setup problem, wrong expectation, real bug or flaky test before changing anything. [3. Investigate failing tests]
- For a flaky test, point at time, time zones, race conditions and shared state, and ask for repeated runs. [3. Investigate failing tests]
- Require fixed expected values. A test that computes its answer with the code under test proves nothing. [4. Review test quality and coverage]
- For critical paths, ask for proof that a key assertion fails when the behavior is broken. [4. Review test quality and coverage]
- Treat any test that did not run as unverified, and ask for it to be reported. [2. Add and run the tests]

## Watch out
- The page has a person approve the test cases before they are written. Drop that pause when the person wants one uninterrupted run, and ask for the list of cases in the final report.
