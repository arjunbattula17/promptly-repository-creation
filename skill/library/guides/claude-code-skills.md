---
title: "Extend Claude with skills"
url: https://code.claude.com/docs/en/skills
fetch_url: https://code.claude.com/docs/en/skills.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Turn a prompt that will be reused into a skill or slash command, or write a prompt that starts or mentions a skill"
---
# Extend Claude with skills

**Use when:** the draft is a prompt the user will run again and again, a SKILL.md or slash command, or a prompt that starts or mentions a skill.

## Rules
- Suggest a skill when the user keeps pasting the same instructions, checklist or procedure, or when a CLAUDE.md section has become a procedure. [introduction]
- Write the `description` as what it does and when to use it, with words users would naturally type. Put the main use first, because `description` plus `when_to_use` is cut at 1,536 characters in the listing. [Frontmatter reference; Skill not triggering]
- Say what to do. Leave out narration of how and why. The body stays in context after it loads, so every line keeps costing tokens. [Types of skill content]
- Word lasting guidance so it covers the whole task, for example running tests after every edit. The file is not read again on later turns, so do not write such guidance as a one-time step. [Skill content lifecycle; Claude stops following a skill]
- Put the most important instructions near the top. After compaction only the first 5,000 tokens of each invoked skill are kept, within 25,000 tokens for all skills. [Skill content lifecycle]
- Keep SKILL.md under 500 lines. Move reference material to other files and say what each holds and when to read it. [Add supporting files]
- Decide whether it is reference or a task. Reference is conventions Claude applies to current work. A task is step-by-step instructions for one action. [Types of skill content]
- Add `disable-model-invocation: true` for anything with side effects or where timing matters, such as deploy, commit or sending a message. [Control who invokes a skill]
- Use `$ARGUMENTS`, `$0` or named arguments for the parts that change. Without a placeholder, the user's text is added at the end. [Pass arguments to skills]
- Inject live data with a command line in the skill when the task depends on current state, such as the diff, so Claude does not guess it. [Inject dynamic context]
- Use `context: fork` only for a skill with a complete task. The subagent sees no conversation, and guidelines without a task return nothing useful. [Run skills in a subagent]
- To run a skill from a prompt, put `/name` first in the message. Later in the text it only permits Claude to run it. To mention a skill without permitting it, leave off the slash. [Where you write the skill's name]
- To ask for deeper reasoning each time a skill runs, include `ultrathink` in its content. [Inject dynamic context]
- Move a step that must happen every time into a hook. [Claude stops following a skill]
- Test with a few realistic prompts in fresh sessions, with and without the skill. Check separately whether it starts when it should and whether the output is right. [Evaluate and iterate on a skill]

## Watch out
- A skill that starts too often needs a more specific description or manual invocation only. [Skill triggers too often]
- With many skills installed, descriptions of the least used ones are dropped to fit a budget of 1% of the context window. [Skill descriptions are cut short]
- claude.ai uploads and the Skills API accept only name, description, license, compatibility, metadata and allowed-tools. Command injection does not work there. [Using skill frontmatter outside Claude Code]
- A failed injected command stops the whole skill, so handle commands that may exit non-zero. [When an injected command fails]
