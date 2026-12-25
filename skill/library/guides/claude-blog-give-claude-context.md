---
title: "Give Claude context: CLAUDE.md and better prompts"
url: https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts
fetch_url: https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts
publisher: "Anthropic"
published: "2026-04-15"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Fix Claude Code drafts on a real repo that dictate steps, paraphrase an error, or never say when the work is done"
---
# Give Claude context: CLAUDE.md and better prompts

**Use when:** almost any Claude Code draft on a real repo, above all one that dictates steps, paraphrases an error or never says when the work is done.

## Rules
- State the outcome and the reason, and let Claude find where to make the change. Describe the crash and who hits it, rather than naming a file, function and line to patch. [1. State the outcome]
- Paste the full error or stack trace word for word. The exact file, line and message are what locate the fault. [2. Give it the error]
- For work across more than a couple of files, ask for a plan with no changes yet, review it, then go step by step. [3. Plan Mode]
- If the user already knows the relevant file, include it as an @path. [4. Point at files]
- Write acceptance criteria up front: tests pass, matches the other handlers, no new dependencies. [5. Say what done looks like]
- Keep one task per conversation. If a draft holds unrelated tasks, suggest separate prompts. [6. One task per conversation]
- When revising after a miss, say only what is wrong and what must stay, such as keeping a public signature. [7. Correct it like a colleague]
- Put lasting material in CLAUDE.md: commands, conventions, a three-sentence architecture, hard constraints and known traps. Leave out API docs, history, the obvious, and rules the team does not follow. [What belongs in it]
- Add a rule when Claude gets the same thing wrong twice. Delete stale rules, since outdated ones are worse than none. [How often to update it]

## Watch out
- Written for Claude Code on a codebase. The author says these are not generic prompt tips.
- Aim for under roughly 200 lines in CLAUDE.md.
