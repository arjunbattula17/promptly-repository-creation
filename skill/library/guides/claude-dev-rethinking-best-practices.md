---
title: "Rethinking Claude Code best practices"
url: https://claude.dev/blog/rethinking-claude-code-best-practices/
fetch_url: https://claude.dev/blog/rethinking-claude-code-best-practices.md
publisher: "Anthropic (claude.dev blog, Lydia Hallie)"
published: "2026-12-16"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write a prompt for a long Claude Code run nobody watches: definition of done, tests first, limits, blockers, pull request report, split tasks"
---
# Rethinking Claude Code best practices

**Use when:** the draft hands Claude Code a large task to run alone, in the cloud or across several sessions, or when old CLAUDE.md rules need trimming first.

## Rules
- Open an unattended task with what must happen, why, and what is out of scope. The reason and the scope settle many small decisions the user will not be there for. [Run your checks in a hook]
- Define done as a named command that must pass. Add that the tests check the work, so the real problem has to be solved and not only the cases they cover. [Run your checks in a hook]
- Say that nobody is around, that small decisions are Claude's to make, and that it should commit as it goes. [Run your checks in a hook]
- Say what to do when blocked: if something is out of reach or a test looks wrong, push what exists and report the blocker instead of working around it. [Run your checks in a hook; Let one session start the others]
- Name what still needs the user's yes, such as a deploy or a message that leaves the repo. [Let one session start the others]
- Ask for a pull request that covers how it was tested with the output, the decisions made, the risk and how to undo it. Say who merges. [Run your checks in a hook]
- Name the outcomes that would look fine and still be wrong. For a login migration the post lists the old API left in, only new logins moved, and everyone logged out. [Add checks Claude has to pass]
- For a big change, first ask only for acceptance tests: a small set that uses real flows from the outside, shows which fail today and why, and then stops for review. Build in the next step. [Write the tests first]
- Where behaviour must stay the same, ask for generated inputs run through today's code, with results saved to compare later. [Write the tests first]
- Put the tests and files that decide what passes off limits, and say to stop and report if one looks wrong. [Let one session start the others]
- Before the pull request on a bigger change, ask one subagent to review the task and diff, a second to check its findings against the code, then fix what holds up and list the rest with reasons. Say one round is enough. [Let Claude review every PR first]
- For several tasks, give each one its reason and its own check, state which must wait for another, cap how many run at once, keep two off the same files, and ask for the split to be proposed before it starts. [Let one session start the others]
- In a project that already has written rules and checks, a short prompt is enough: the change, the deadline or reason, what done means, and what to leave alone. [Let one session start the others]
- When a cloud run needs something outside the repo, name it, such as the exact repo to push to. Trust settings on the user's laptop do not travel. [Limit what can leave the machine]
- For a survey or audit, ask for the list only and say not to change or run anything yet. [Remove unnecessary instructions; Set deny rules for what you can't undo]
- When trimming a CLAUDE.md, take out folder tours, the tech stack, "think hard" and "be thorough" (effort level sets that), and fixes for months-old mistakes unless they come back. Take out what a linter or hook can check once that tool is set up. Rewrite a rule in capitals as a normal sentence; do not delete it. Keep what the code cannot show, such as the exact test command. [Remove unnecessary instructions]
- Leave out step-by-step instructions when the goal is clear. Put a real procedure, such as a release, in a skill. [Remove unnecessary instructions]
- Give each kept rule its reason and place. "Use the auth helper in API routes, because it refreshes expired tokens" also shows where the helper is not needed. [Remove unnecessary instructions]
- For a mistake that cannot be undone, do not rely on a sentence. Tell the user to add a deny rule, a hook or a CI check. A line such as not pushing before review can be lost when a long session compacts. [Set deny rules for what you can't undo]

## Watch out
- Most of the post is setup (auto mode, deny rules, sandbox, cloud, hooks, CI). Only the parts that change a prompt are listed here.
- It names Opus 5.5 as an example of newer models and does not mention Opus 5.6. It gives no measurements of prompt wording. Its one study is about approvals: a dangerous command was caught by about 14% of 1,053 testers and blocked 89% of the time by auto mode.
- Repo deny rules and hooks do not load in cloud threads of a Claude Code Project, so instructions, CI and review have to carry them there. Projects were in beta. [Check what a thread gets from your repo]
- A cap such as three threads at a time is only a request. There is no setting for it. [Let one session start the others]

Where it differs from other guides
- `claude-code-best-practices.md` (no date shown, read 2026-12-25) tells a reviewer to report only gaps that affect correctness and skip style. This post (2026-12-16) has the first subagent report everything and a second one check it. Our reading: use the two-step version for bigger or risky changes and the narrow one elsewhere.
- `claude-code-best-practices.md` says to clear between unrelated tasks. This post says users need not think about clearing or compacting, but only for a coordinator session in Projects. In an ordinary session, still clear.
- The post says local `/code-review` reads REVIEW.md. Another claude.dev post, "A practical guide to shipping with Claude Code" (2026-11-24), says it does not. The newer post and `claude-code-review-local.md` agree that it does.
- No disagreement found with `model-claude-opus-5-6.md` or `anthropic-gh-prompt-audit.md`. Both back plain wording, reasons beside rules and enforcement outside the prompt.
