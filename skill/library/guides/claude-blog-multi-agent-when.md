---
title: "Building multi-agent systems: When and how to use them"
url: https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
fetch_url: https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
publisher: "Anthropic"
published: "2026-01-23"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write a verifier that cannot approve work after a token check, or judge whether a draft needs several agents at all"
---
# Building multi-agent systems: When and how to use them

**Use when:** drafts that ask for several agents or a separate verifier, and any prompt where a reviewer might approve work after a token check.

## Rules
- Improve the single-agent prompt first. Teams have spent months on multi-agent builds that better prompting of one agent matched. [What is a multi-agent system]
- Use several agents only for context protection, truly parallel work, or tools and instructions that would clash in one agent. [When should you use a multi-agent system]
- Give the work on a feature and its tests to the same agent, because it already holds the context. [Context-centric decomposition]
- Split only along lines with no shared context: separate research regions or topics, front and back end behind an agreed API contract, black-box checking. [Context-centric decomposition]
- Hand a verifier three things: the artifact, clear success criteria, and the tools to check it. It does not need the history of why it was built that way. [Implementing a verification subagent]
- Write the verifier's criteria as concrete actions, such as running the full test suite and reporting every failure, not "make sure it works". [The early victory problem]
- State that the verifier must run the complete suite before it may report a pass. Without that line, verifiers take shortcuts. [The early victory problem]
- Ask the verifier for negative tests: inputs that should fail, with confirmation that they do. [The early victory problem]
- Ask it to cover several scenarios and edge cases, not one happy path. [The early victory problem]
- Use a separate agent to check claims and citations in written work, or compliance with a policy document. [Where verification subagents work]

## Watch out
- Multi-agent runs typically used 3 to 10 times more tokens than one agent on equivalent tasks in Anthropic's testing, and often took longer overall. The gain is thoroughness.
- The page says more capable orchestrators (it names Claude Opus 4.5) can increasingly judge subagent work without a separate verifier. It still recommends one where checks need special tools or must be an explicit checkpoint.
- The code samples are for API builders.
