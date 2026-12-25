---
title: "Skill authoring best practices"
url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
fetch_url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Writing a Skill, a slash command, or any reusable instruction file that Claude loads later"
---
# Skill authoring best practices

**Use when:** Writing a Skill, a slash command, or any reusable instruction file that Claude loads later.

## Rules
- Assume Claude is already capable. Keep only what it does not know, and test each paragraph against its token cost. [Concise is key]
- Match freedom to risk. Give exact commands for fragile or ordered work, and general direction where many approaches are fine. [Set appropriate degrees of freedom]
- Write the description in the third person. Say what the Skill does and when to use it, with the words a user would say. [Writing effective descriptions]
- Avoid vague names and descriptions such as "helper" or "Processes data". Claude may choose among 100+ Skills by description alone. [Naming conventions; Writing effective descriptions]
- Keep the main file under 500 lines. Move detail into files split by domain, so only the relevant one is read. [Progressive disclosure patterns]
- Link every reference file directly from the main file. Claude may only preview files that are reached through other files. [Avoid deeply nested references]
- Put a contents list at the top of any reference file over 100 lines. [Structure longer reference files with a table of contents]
- For long workflows, give numbered steps and a checklist that Claude copies and ticks off. [Use workflows for complex tasks]
- Build in a loop: check, fix, check again, and move on only when the check passes. A style guide can serve as the check. [Implement feedback loops]
- For batch, destructive or high-stakes work, have Claude write a plan file, validate it, and only then execute. [Create verifiable intermediate outputs]
- Use one term for one thing throughout. [Use consistent terminology]
- Say whether a template is mandatory or a default to adapt. [Template pattern]
- Show input and output pairs when style matters. [Examples pattern]
- Send different cases to different workflows with an explicit decision point. [Conditional workflow pattern]
- Give one default tool or method plus an exception, not a menu. [Avoid offering too many options]
- Leave out dates and facts that will go stale, or keep them in a section for old patterns. [Avoid time-sensitive information]
- Say whether a script should be run or read. [Provide utility scripts]
- Name MCP tools in full, as `ServerName:tool_name`, or Claude may not find them. [MCP tool references]
- List the packages a script needs. Do not assume they are installed. [Avoid assuming tools are installed]
- Before writing much, run the task without the Skill, note the failures, and build three test scenarios from them. [Build evaluations first]
- Test in a fresh session on real tasks, then report the specific failure back to the session that wrote the Skill. [Develop Skills iteratively with Claude]

## Watch out
- Detail that suits Opus may be too little for Haiku. Test on every model that will use the Skill.
- Format limits: name up to 64 characters in lowercase letters, numbers and hyphens, without "anthropic" or "claude"; description up to 1,024 characters; no XML tags in either.
