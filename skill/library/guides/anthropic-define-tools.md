---
title: "Define tools"
url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
fetch_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Writing prompts that define tools or MCP servers, or that need Claude to pick the right tool"
---
# Define tools

**Use when:** Writing prompts that define tools or MCP servers, or that need Claude to pick the right tool.

## Rules
- Put the most effort into tool descriptions. The page calls them "by far the most important factor in tool performance". [Best practices for tool definitions]
- In each description, cover what the tool does, when to use it, when not to, what each parameter means, and what it does not return. Aim for at least 3 to 4 sentences. [Best practices for tool definitions]
- Merge related actions into one tool with an action parameter, so there are fewer similar choices. [Best practices for tool definitions]
- Prefix tool names with the service when several services are involved. [Best practices for tool definitions]
- Ask for tool output that holds only useful fields and stable, meaningful identifiers. [Best practices for tool definitions]
- If a parameter asks why a call is made, ask for a short explanation or evidence. Never ask for thinking or step-by-step reasoning there. [Best practices for tool definitions]
- Add example inputs for tools with nested or format-sensitive parameters, after the description is good. [Providing tool use examples]
- To steer toward one tool, name it in the user message. Claude may still answer without it, so check. [Alternatives to forced tool use]

## Watch out
- Most of this applies when you build a tool or an MCP server, not when you use existing ones.
- Forced tool use returns an error on Claude Opus 5.6 and 5.5, Sonnet 5.6 and 5.5, Fable 5.2 and 5.1, and Mythos 5.2 and 5.1 (API setting).
