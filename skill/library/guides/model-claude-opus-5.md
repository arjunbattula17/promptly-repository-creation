---
title: "Prompting Claude Opus 5"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 5"
license: "All rights reserved / not stated"
group: "Target model"
when: "Clean up a Claude Opus 5 prompt with verification steps, delegation rules, scope creep or length problems, or write a code review prompt"
---
# Prompting Claude Opus 5

**Use when:** the prompt will run on Claude Opus 5, above all for coding, code review, reports or agents that use subagents, or when it carries verification steps, delegation rules or length problems from an older model.

## Rules
- Give the complete task specification at the start and let the model run. It performs best that way on hard coding work. [Capability improvements]
- For code review, ask for every finding and filter in a separate pass. "Only report high-severity issues" or "be conservative" can be followed literally and hide real bugs. [Capability improvements]
- Remove explicit verification steps, such as a required final check or a subagent that verifies. This model checks its own work, so they cause over-checking and waste tokens with no gain in quality. [Task scope and over-verification]
- Leave out "double-check your answer" and similar lines for the same reason. [Self-correction]
- For a narrow task, state the scope: deliver what was asked, make routine calls alone, ask only when two readings would lead to materially different work, and mention a better approach in one sentence without switching to it. [Task scope and over-verification]
- Ask for the reply length wanted. Effort controls how much the model thinks and does not reliably shorten what it says. [Response length and verbosity]
- In a long system prompt, repeat the length request briefly near the end. [Response length and verbosity]
- For reports and other files, give length guidance separately from chat replies: match the length to the need and leave out filler sections, repeated summaries and boilerplate. [Written deliverable length]
- To change how much it narrates, describe when updates should come and what they should look like. Ask for the final message to open with the outcome. [User-facing progress updates]
- Show examples of the communication style wanted. They tend to work better than saying what not to do. [User-facing progress updates]
- Say when a subagent is worth it: large, independent, parallel pieces of work. Say that work which takes a handful of tool calls should not be handed off. [Controlling subagent spawning]
- Ask it to mention corrections to earlier statements only when the error changes the user's code, conclusions or decisions. [Self-correction]
- For slides, spreadsheets and documents, name the styles or templates to follow. [Capability improvements]
- Do not ask for its thinking word for word or in a fixed format. Ask for a short explanation or a summary of actions instead. [Reasoning in the response]

## Watch out
- These behaviors are described against Claude Opus 4.8 and earlier Opus models. The Claude Opus 5.5 page calls them a reasonable starting point for that model, but Claude Opus 5.6 writes more concisely than Claude Opus 5.5, so the shortening advice may not be needed there.
- The advice to drop verification steps is about this model. The Claude Haiku 5.5 page recommends the opposite for coding agents at `low` and `medium` effort.
- The default effort here is `high`, not `medium`. Use `low` or `medium` where quality holds, and `xhigh` for demanding coding and agentic work. [Capability improvements]
- The advice on running with thinking disabled applies only to API callers using that setting. In that case, remove any rule against thinking, and ban internal tags in general terms instead of naming thinking tags. [Running with thinking disabled]
