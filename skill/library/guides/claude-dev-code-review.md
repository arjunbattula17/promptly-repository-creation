---
title: "How the Claude Code team does code review"
url: https://claude.dev/blog/solving-code-review-at-anthropic/
fetch_url: https://claude.dev/blog/solving-code-review-at-anthropic.md
publisher: "Anthropic (claude.dev blog, Addy Osmani, Morgan Westlee Lunt and Qing Wang)"
published: "2026-10-15"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Write a REVIEW.md or a repeating review-and-fix prompt that finds real bugs, stays quiet on trivia and stops after a few rounds"
---
# How the Claude Code team does code review

**Use when:** the draft is a REVIEW.md, a standing reviewer, or a loop in which one agent reviews and another fixes. For a single review of a diff, start with `claude-code-review-local.md`.

## Rules
- Ask the user what failure looks like in this repo and put it first. The post's examples: documentation fails when it lies, configuration when it sends things to the wrong place. [The work is verified before anyone else looks]
- Give the reviewer the change's stated purpose and three questions: does it solve the problem, does it fit the system, does it break something else. For a bug fix, ask whether it reaches the root cause. [AI review on every pull request]
- Require a file and line as evidence, not a guess from a name. [The work is verified before anyone else looks]
- Cap the nits and list paths to skip. A person can ignore a nit, but an agent fixes it, which causes another commit and another review. [The work is verified before anyone else looks; How we make the reviewer better]
- Ask for a summary that opens with a count and says plainly when there is nothing to fix. [The work is verified before anyone else looks]
- Have separate agents confirm each finding before it is reported. [AI review on every pull request]
- Mark bugs the change did not introduce as already there. [AI review on every pull request]
- Ask for every finding to be fixed or closed with a reason. [AI review on every pull request]
- Limit the loop. After three rounds the team's reviewer asks the author to rethink the approach. [How we make the reviewer better]
- After the first few passes, review only the new changes and do not repeat findings already posted. [How we make the reviewer better]
- Report the kind of bug, not one line, so every instance is fixed at once. [How we make the reviewer better]
- Scale depth to what a missed bug would cost: a quick pass for routine changes, a deep one where a miss is expensive. Our reading: billing, login, CI and release files are good candidates, since the post always wants a person to approve those. [How you can adopt this process]
- For your own change, ask for the output of the test, build or screenshot comparison instead of a statement that it is done, then a review of the diff by a subagent with fresh context. [The work is verified before anyone else looks]
- To learn a part of the code, ask for an explainer of exactly that part, not a tour of the whole codebase. [Sharing context across the team]

## Watch out
- One pull request went through more than fifty rounds of review and fixes overnight. About 59% of the code the reviewer kept flagging had been there since its first pass. [How we make the reviewer better]
- After the team capped rounds, narrowed re-reviews and stopped repeats, pull requests that passed after one round of review and fixes rose from 65% to 78%, and those needing five or more rounds fell from 8.9% to 1.5%. This is a before-and-after comparison of all the changes together. [How we make the reviewer better, figure D]
- The numbers are about the whole process, not prompt wording. From June to September 2026 merged pull requests more than doubled and the share reverted fell by more than 40 percent. No model is named, and the post is older than Opus 5.6.
- The post quotes an estimate that a way to verify makes results two to three times better. That is one engineer's judgment, not a measurement. [The work is verified before anyone else looks]
- Approval tiers, merge queues and classifiers in the post are team setup. Leave them out of a prompt.

Where it differs from other guides
- This post (2026-10-15) says CLAUDE.md tells Claude the stack, conventions, goals and non-goals. `claude-dev-rethinking-best-practices.md` (2026-12-16) says the stack can be removed, and `claude-code-best-practices.md` (no date shown, read 2026-12-25) leaves out whatever Claude can find in the code. Follow the newer advice: keep conventions, goals and non-goals.
- `claude-code-best-practices.md` tells a reviewer to skip style. This post has REVIEW.md cap the nits, and says the team's own pull request reviewer drops findings that are only about style or cleanup. Skipping style is the safer default when an agent will act on the findings.
- No disagreement found with `model-claude-opus-5-6.md` or `anthropic-gh-prompt-audit.md`.
