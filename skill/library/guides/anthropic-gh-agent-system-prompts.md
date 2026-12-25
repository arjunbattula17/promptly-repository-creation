---
title: "System Prompt Design Patterns (plugin-dev agent-development)"
url: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/plugin-dev/skills/agent-development/references/system-prompt-design.md
fetch_url: https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/plugin-dev/skills/agent-development/references/system-prompt-design.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Prompts that other people or systems reuse"
when: "Write the system prompt of a Claude Code subagent or another agent that works alone"
---
# System Prompt Design Patterns (plugin-dev agent-development)

**Use when:** writing the system prompt of a Claude Code subagent or another agent that works alone.

## Rules
- Address the agent as "you" and name one clear specialty. [Writing Style; SKILL.md]
- Make responsibilities concrete: find missing type annotations, not "Help the user with their code". [Common Pitfalls]
- Say how to look, not only what for: check every database query for parameters, instead of "look for security issues". [Clarity and Specificity]
- Define severity levels by meaning, such as critical for security and minor for style. [Clarity and Specificity]
- Specify the report: sections, file and line for each finding, and a fix. [Undefined Output]
- Cover the awkward cases: nothing found, too many findings (group them and show the top 10), unclear input, a failed step. [Patterns 1-4]
- For a checking agent, state the rule for pass and fail. [Pattern 3]
- For review agents, assume recent changes rather than the whole codebase unless told otherwise. [Agent creation prompt]
- In the description, give the conditions for use, 2-4 typical situations, and when not to use it. Describe situations rather than quoting user phrases. [SKILL.md; Agent creation prompt]
- Give only the tools it needs. [SKILL.md]
- Test on a typical task, an unclear one, a very large input and an empty one. [Testing System Prompts]

## Watch out
- The files disagree on length: the reference suggests 500 words minimum and up to 5,000, while SKILL.md says 500-3,000 characters is best with a 10,000 character limit.
- The template with fixed role, duties and 8-12 process steps is what anthropic-gh-prompt-audit calls over-specified for current models. Keep the output format and edge cases; write steps only where order matters.
- No measurements are given.
