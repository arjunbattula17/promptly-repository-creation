---
title: "How Claude remembers your project"
url: https://code.claude.com/docs/en/memory
fetch_url: https://code.claude.com/docs/en/memory.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Write CLAUDE.md, AGENTS.md or rules text, or move standing rules out of a prompt that keeps repeating them"
---
# How Claude remembers your project

**Use when:** the draft is a CLAUDE.md, AGENTS.md or rules file, or it repeats standing rules that belong in one of those files instead of in the prompt.

## Rules
- Move a rule out of the prompt and into CLAUDE.md when it holds for every session: Claude made the same mistake twice, a review caught it, or the user keeps retyping it. [When to add to CLAUDE.md]
- Do not put everything there. Use a skill for a multi-step procedure and a path-scoped rule for one part of the codebase. [When to add to CLAUDE.md]
- Write each instruction so it can be checked: a number, an exact command or a path. Replace words like "properly" and "organized". [Write effective instructions]
- Group instructions under headers and bullets. Dense paragraphs are harder to follow. [Write effective instructions]
- Aim for under 200 lines per file. Longer files cost context and lower adherence. Splitting into `@` imports does not reduce the cost, because imports load too. [Write effective instructions]
- Look for contradictions before adding a rule, including against the files already loaded. When two rules conflict Claude may pick either one. `/doctor prompt-audit` (v2.1.283 or later) looks for conflicts, dead references and wording meant for older models. [Write effective instructions; Audit your instruction files]
- Do not count on a personal rule beating a project rule, or the reverse. Load order is not override order. [User-level rules]
- Put anything that must survive compaction in the project-root CLAUDE.md, which is read again afterwards. Instructions given only in chat can be lost, and path-scoped rules and subdirectory files come back only when Claude next works with matching files. [Instructions seem lost after /compact]
- To save a rule from a prompt, say where. "Remember" goes to auto memory; asking to add it to CLAUDE.md edits that file. [View and edit with /memory]
- To point at another file from CLAUDE.md, use `@path`. A sentence telling Claude to read a file works only if Claude decides to open it. [Import additional files; Remove an earlier AGENTS.md workaround]
- For something that must happen at a fixed point, such as before each commit, recommend a hook. [Claude isn't following my CLAUDE.md]

## Watch out
- CLAUDE.md is delivered as a user message after the system prompt. Claude tries to follow it but it is not enforced. [Claude isn't following my CLAUDE.md]
- By default AGENTS.md is read only when there is no CLAUDE.md or CLAUDE.local.md in the working directory or above it. Reading it directly needs Claude Code v2.1.277 or later. [AGENTS.md]
- A path-scoped rule loads when Claude reads or edits a matching file with its file tools or views it with a command such as `cat`, but not when it changes one with a command such as `sed -i`. [Path-specific rules]
- Commit and pull request rules in CLAUDE.md can compete with Claude Code's built-in git instructions. Settings can turn those off. [Claude isn't following my CLAUDE.md]
