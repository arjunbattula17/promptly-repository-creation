---
title: "How the Claude Code team thinks about verification"
url: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
fetch_url: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification.md
publisher: "Anthropic (claude.dev blog, Addy Osmani)"
published: "2026-11-16"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Defining and checking \"done\""
when: "Pick the right check for a coding draft: end-to-end, property or old-versus-new tests, running the app, and when to stop retrying"
---
# How the Claude Code team thinks about verification

**Use when:** a coding draft says "test it" or "make sure it works" and needs a check that fits the change and is hard to fool.

## Rules
- Ask for the changed app or service to be run and used the way a person would. The team ranks this above tests. Name the means: browser for web, simulator for mobile, computer use for desktop, a local run for backend work. [Verification means running the change]
- If only one kind of test fits, choose end-to-end. Name the user flow from start to finish, such as adding to a cart, paying and reaching the confirmation page. Unit tests can pass while the feature is broken. [E2E tests]
- For parsers, money, migrations, retries or optimised code, state what must always be true and ask for a property test with generated inputs. [Property tests]
- Typical properties: encode then decode returns the original, a balance never goes negative, doing it twice equals doing it once, the fast version matches the simple one. [Property tests]
- For a rewrite or migration that must behave the same, ask for old and new to be run on the same random inputs or a sample of real traffic. Say which differences to ignore, such as whitespace, and list the approved changes. [Differential tests]
- If the written spec no longer matches production, do not use it as the only reference. Property tests help here. [Property tests]
- Set a retry limit. The team stops and brings in a person when a check still fails after three rounds. [Failing tests require human attention]
- Order the checks: tests, build and linter locally before a pull request, slower shared checks after. [Changes can't modify their own checks]
- Say that the change may not alter the check that judges it. [Changes can't modify their own checks]
- Point a second review at what earlier rounds found, instead of starting from zero. [One reviewer, multiple rounds]
- Tune one reviewer with clear instructions on what matters in this code before adding another. A second, costlier reviewer is often the worse choice. [One reviewer, multiple rounds]
- Tie a checklist item to something visible in the diff, so only the items that apply are checked. Their example: when session storage changes, ask whether older transcripts still load. [Reliability checks trigger on the diff]
- Ask for findings sorted as must fix, should fix or nit, with bugs that were already there marked separately. [Test your checks on what actually matters]
- For a flaky test, ask for the root cause and rule out skipping it, adding sleeps or retrying until it passes. [Turn misses into rules]
- Turn a repeated review comment or revert into a lasting rule only when it came up in at least two pull requests and can be seen in a diff. One miss can be enough if it caused a known incident and the reviewer missed it in a small diff. Prune old rules. [Turn misses into rules]

## Watch out
- One measured result: in Anthropic's tests on structured file generation, a separate grader with a rubric raised task success by up to 10 points over a standard prompting loop, most on the hardest problems. The post does not name the model. [introduction]
- The rest describes one team's practice in its own repo. No model is named, and the post is older than Opus 5.6.
- When the team cannot find a flaky test's cause, Claude deletes the test and writes down why. Do not put that in someone's prompt unless they agree. [Turn misses into rules]
- Much of the post is about gates, stamps and evaluating reviewers, which is setup and not prompt wording.

Where it differs from other guides
- It asks for more checking, while `claude-dev-opus-5-6.md` (2026-12-21) caps testing on small fixes because Opus 5.6 already checks more by default. This post is from 2026-11-16. Our reading: name one fitting check and let the risk decide how much more.
- No direct disagreement with `anthropic-gh-prompt-audit.md` or `claude-code-best-practices.md` (no dates shown, read 2026-12-25). Both ask for a named check, which is what this post describes. The audit guide removes only generic "double-check" lines. `model-claude-opus-5-6.md` (also undated) does not cover choosing tests.
