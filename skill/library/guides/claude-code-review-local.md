---
title: "Review locally with /code-review"
url: https://code.claude.com/docs/en/code-review-local
fetch_url: https://code.claude.com/docs/en/code-review-local.md
publisher: "Anthropic (Claude Code docs)"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Handle drafts that ask for a review of code, a diff, a branch or a pull request, including when to use the command and not a custom prompt"
---
# Review locally with /code-review

**Use when:** the draft asks Claude to review code, a diff, a branch or a pull request.

## Rules
- For a general bug review of a diff, recommend `/code-review` and do not write a long custom review prompt. Asking in plain words can start it too. [Run /code-review; Let Claude start the review]
- Settle the target: the current branch by default, or a PR number, a path, a branch or a commit range. [Choose what to review]
- Put the effort level first, then flags, then the target. Without `ultra`, all remaining text is read as the target, so do not add free-form instructions after it. [Choose what to review; Text after the effort level and flags]
- If the user has a specific concern, write a plain prompt or a reviewer subagent, use `REVIEW.md` for lasting review rules, or use `/code-review ultra <note>`, which attaches the text to a cloud review. [Text after the effort level and flags; Change or build on the review]
- Ask whether findings should only be reported, fixed (`--fix`) or posted on the pull request (`--comment`). Without `--fix` the review is asked only for a report. [What the review reads and edits]
- Choose `low` for a few high-confidence findings and `medium` to `max` for wider coverage. With no level typed, the last typed level is reused, or the session's effort if none was ever typed. [Tune effort and arguments]
- If the user wants style points or old bugs too, add `--include-nits` and `--include-pre-existing`. [Show nits and pre-existing bugs]
- For cleanup only, use `/simplify`. To confirm that a change works in the running app, use `/verify`. [Change or build on the review]

## Watch out
- On Fable models and Claude Opus 5.5 or later, every level below `max` hides nits and pre-existing bugs by default. Security problems and `REVIEW.md` violations still appear. An empty report does not mean there are no minor issues. [Show nits and pre-existing bugs]
- On Claude Opus 5 at medium or high, a review with no target can skip commits already pushed upstream. Pass a range to cover the whole branch. [Choose what to review]
- A background review with `--fix` makes edits that `/rewind` may not restore. Use git to undo them. [What the review reads and edits]
- `ultra` runs in the cloud and needs a claude.ai account. It is not offered on Bedrock, Google Cloud or Foundry, where a local review runs instead. [Escalate to ultrareview]
