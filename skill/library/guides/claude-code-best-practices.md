---
title: "Best practices for Claude Code"
url: https://code.claude.com/docs/en/best-practices
fetch_url: https://code.claude.com/docs/en/best-practices.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Sharpen any coding or repo prompt, above all one that is vague, has no check, uses old habits such as capitals or 'think hard', or will run unattended"
---
# Best practices for Claude Code

**Use when:** the draft is any coding or repo task for Claude Code, above all when it is vague, has no check, carries old habits (capitals, "think hard", "keep going"), or will run unattended.

## Rules
- Put in only what Claude cannot get from the repo: team decisions, unwritten processes, required environment variables, preferences. For each fact ask whether Claude could find it by reading the code and whether it would actually look. If both are yes, cut it. [Tell Claude what it can't see]
- For a fix, give the symptom, where to look, and what fixed looks like. The page's bug example also asks for a failing test that reproduces the problem before the fix. [Write a specific prompt]
- When two approaches are both reasonable and the user cares which one is used, state the choice up front. Claude cannot read that preference from the code. [Write a specific prompt]
- Name an existing file as the pattern to follow, and state hard limits such as no new libraries. [Write a specific prompt]
- Hand over the real thing instead of describing it: `@path` for a file, a pasted screenshot, piped command output. [Write a specific prompt]
- Claude reads requests conservatively and builds the smallest thing that satisfies them. If the user wants the fuller version, say "be ambitious" and list what full means, such as empty states, error states and keyboard use. [Write a specific prompt]
- Leave out "think step by step", "think hard" and "be thorough" as a way to get more reasoning. They only nudge within the current effort setting. Recommend `/effort` for the session, or put `ultrathink` in the prompt when only that one message needs deeper reasoning. [Write a specific prompt; Change the model and effort]
- When the user has not worked out what they want, write a prompt that has Claude interview them until it could write the spec, then save the spec to a file. Build from that file in a fresh session. [Brainstorm with Claude first]
- Give one check that returns pass or fail and that Claude can read: a test file, a build exit code, a linter, a diff against a fixture, or a screenshot beside the mockup. Tell it to run the check and continue until it passes. [Give Claude a check to run]
- Ask for evidence at the end: the command that was run and its output, or the screenshot. A bare claim that tests pass says little. [Give Claude a check to run]
- For a review against a plan, ask for a subagent review of the diff against the spec file. Say to check every requirement and listed edge case, report only gaps that affect correctness, and skip style. Without that limit a reviewer always finds something, and fixing all of it adds needless code. [Review against your spec]
- Write instructions in plain wording. On current models, IMPORTANT and capitals mostly make Claude over-apply the rule. [What you can stop doing]
- Leave out "keep going", "loop until done" and "don't be lazy". Give a check to pass instead. [What you can stop doing]
- If a rule can have no exceptions, do not rely on the prompt. Tell the user it belongs in a hook, a deny rule or a managed setting, because following a written line is always Claude's call. [Deterministic and non-deterministic instructions]
- Ask for a subagent only for independent parallel pieces, long noisy output, a reviewer that has not seen the reasoning, or a worker with fewer tools. Ask it for a short summary back. Do not delegate in the hope of a smarter answer. [Know what subagents cost]
- Do not describe the architecture or file layout in CLAUDE.md, and by the same test leave it out of a prompt. Claude reads the repo itself. [What you can stop doing]
- For an unattended run, the prompt and its settings must answer five things: what done looks like, how to check it, what may be touched, what stops the run, and where the result goes and who signs off. [Let Claude run without you]
- For a batch over many files, write one prompt per file with a fixed short reply such as OK or FAIL, try it on three files, fix the prompt, then run the rest. For one mechanical change in an open session, `/batch <change>` splits the work and shows a plan to approve first. [Run Claude from a script; Run sessions in parallel]
- After two failed corrections, recommend `/clear` and one new prompt that includes what was learned, not a third correction. [Steer the session]
- Do not carry unrelated tasks in one conversation. Suggest `/clear` between them, since a focused context gives better answers and costs less. [Keep cost and context down; What you can stop doing]

## Watch out
- A vague prompt is fine for open exploration, such as asking what could be improved in a file. The cost is a few more corrections. [Write a specific prompt]
- The page says a first plain prompt in a fresh session in most cases works with no setup, so a simple request may need nothing added. [introduction]
- A limit such as not pushing before review does act as a block signal in auto mode, but it can be lost when the conversation compacts. Use a deny rule for anything that matters. [Change the permission mode]
- The page says the default Opus runs at medium effort on most plans, high or xhigh suits work where cases are easy to miss, and max tends to overthink ordinary tasks. [Change the model and effort]
- `/goal` is rarely needed while the user is watching. It matters for long background runs. [Give Claude a check to run]
- The advice is for current models in general. The page gives no measured results and does not name Opus 5.6. [What you can stop doing]
