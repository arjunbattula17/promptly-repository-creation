---
title: "Unhobbling agent harnesses"
url: https://claude.dev/blog/unhobbling-agent-harnesses/
fetch_url: https://claude.dev/blog/unhobbling-agent-harnesses.md
publisher: "Anthropic (claude.dev blog, Lance Martin)"
published: "2026-12-08"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Cut lines from an agent prompt that add cost without better results: repeat checks, forced delegation, fixed steps, 'be careful', tight budgets"
---
# Unhobbling agent harnesses

**Use when:** the draft is an agent's system prompt or a long-running task that carries repeated checks, fixed steps, required subagents, "be careful" lines, or a time or token budget.

## Rules
- Remove "double-check your work" and orders to look things up again after each action. Models from Opus 5 on check their own work. [Verification rituals]
- Put one check on the finished work, against clear completion criteria, instead of a review after every step. [Redundant review steps; Overall guidance]
- When a check fails, send back the specific failure and limit the retries. [Overall guidance]
- Do not ask for reasoning to be written out or put in brainstorm tags. On Opus 5.5 that may cause a request to be declined. [Reasoning scaffolds]
- Give the goal, the reasons and the completion criteria. Write steps only when their order or completeness matters. [Overall guidance]
- Replace a fixed rule with the principle behind it where the right answer depends on the project. The post's example swaps a rule against code comments for matching the comment style of the surrounding code. [Fixed process guidance]
- For each rule that stays, say when it applies and why. [Overall guidance]
- Say when handing work to a subagent is worthwhile. Do not make it mandatory. [Mis-calibrated sub-agents; Overall guidance]
- Let Claude divide the work by the context each part needs. Do not assign fixed roles that copy an org chart. [Overall guidance]
- State the real time and token limits it should plan around, sized to the task. Claude cannot plan around a limit it does not see, and one that is too small makes it wrap up early. [Hiding or distorting resource signals; Overall guidance]
- Say whether to finish quickly or to use all the time available. [Overall guidance]
- If it stops too early, name the kinds of stops to avoid and keep the approvals that are required. [Overall guidance]
- Take out "be extra careful", IMPORTANT, MUST and CRITICAL, and set how hard Claude works with the effort level. If work looks shallow, try higher effort before adding instructions. [Boosters; Overall guidance]
- For an unattended run, give a way to report problems with the task or environment, such as a missing file, a login that fails or a tool that fails silently. The post suggests a tool; asking for these in the final report is our simpler version for a typed prompt. [Applying this guidance]

## Watch out
- The cost and budget figures come from Anthropic's own "toy support-desk benchmark". The post gives the size (44 tickets) and the model (Claude Opus 5.5) only for the repeat-lookup test, and does not mention Opus 5.6.
- Added cost per ticket: repeat lookups about 23% and a reviewer on every tool call about 89%, both with no better results. Required delegation added about 55% and "be extra careful" about 11%; for these two the post does not say whether results changed. [Verification rituals; Redundant review steps; Mis-calibrated sub-agents; Boosters]
- Budget test: with 6,000 tokens for 12 tickets, 41% of the last five tickets in a shift were resolved, against 100% with 40,000. Nothing enforced the limit; seeing the countdown was enough. [Undersized token budgets]
- Claude Code dropped over 80% of its system prompt for models like Opus 5 and Fable 5 with no measurable loss on coding evaluations. That is about a system prompt. It is not a reason to strip context from a user's request. [Fixed process guidance]
- The advice may not fit every setup. The post says to compare score and cost before and after a change. [Applying this guidance]

Where it differs from other guides (this post: 2026-12-08; the three below show no date and were read 2026-12-25)
- `anthropic-gh-prompt-audit.md` says not to state time, token or budget limits that may not be real. This post says to show the real ones. They fit together: state a limit only if it is real and big enough for the task.
- `claude-code-best-practices.md` still recommends a subagent review of the diff against the spec. That is a check on finished work, which this post also supports. It argues only against reviews between steps.
- `model-claude-opus-5-6.md` agrees on effort first and on not asking for written-out reasoning.
