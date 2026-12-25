---
title: "Claude Code power user tips"
url: https://support.claude.com/en/articles/14554000-claude-code-power-user-tips
fetch_url: https://support.claude.com/en/articles/14554000-claude-code-power-user-tips
publisher: "Anthropic"
published: "not shown (page data says last updated 2026-12-17)"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Decide how a Claude Code result will be proven, for larger features, migrations, bug fixes or redoing a weak first attempt"
---
# Claude Code power user tips

**Use when:** Claude Code drafts for larger features, migrations, bug fixes or redoing a weak first attempt, and for deciding how the result will be proven.

## Rules
- Always give Claude a way to check its own output. The page calls this its most impactful tip. [Verification]
- Match the check to the field: a command, a test suite, a simulator or a browser. For web work, make sure it can use a browser. [Verification]
- Ask for proof, for example a comparison of behavior between main and the feature branch. [Prompting effectively]
- Write a detailed spec before handing work off. More detail gives better output. [Prompting effectively]
- For complex work, start in plan mode and put the effort into the plan. A second Claude can review the plan as a staff engineer would. [Planning before building]
- If the work goes sideways, go back and re-plan rather than correcting mid-stream. [Planning before building]
- After a mediocre first attempt, ask it to use what it now knows, discard that version and build the cleaner solution. [Prompting effectively]
- For a large migration, ask for batches in isolated worktrees, with each agent testing its own changes end to end. [Working in parallel]
- For bugs, give the thread, logs or failing CI and state the goal. Do not micromanage how. [Tool integrations]
- For very long runs, ask for a background agent to verify at the end, or use a Stop hook when the check must be deterministic. [Long-running tasks]
- Dictation is fine as a starting point. The team says speaking is about 3x faster than typing and gives more detailed prompts. [Voice input]

## Watch out
- Tips from individual engineers, not measured rules. The page itself says to experiment.
- Commands and defaults change often. The page says to verify version details in the Claude Code docs.
- Adding "use subagents" spends more compute. It is not a free improvement.
