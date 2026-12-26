# Core rules for a finished prompt

Read on every run. Names in brackets are guides in `library/guides/` that the rule comes from. "User" marks a rule set by the owner of this skill, which beats any guide.

## Content

- Write for a capable person who has none of the background. Give the goal, the reason, the context, the limits, the form of the result and what done means. [anthropic-prompting-best-practices, claude-blog-prompt-engineering-2026]
- Give the reason behind a limit. It lets the reader settle related choices the prompt does not cover. [anthropic-prompting-best-practices]
- Keep what only the user can supply. Cut what the reader already knows or can find in the files, and restated defaults such as "be accurate". Do not cut context to make it short. [anthropic-gh-prompt-audit, claude-code-best-practices]
- Say what result is wanted and leave the method open. Fix a tool, library, algorithm or order of steps only if the user asked for it, the repo requires it, or only one order is safe. [User, anthropic-gh-prompt-audit]
- Name the files, folders and existing code that matter, and a file to copy the pattern from if there is one. [claude-code-best-practices]
- Describe the project, not the machine you are on. What you saw only here, such as a missing package or a failing test, may differ where the prompt runs: write it as "if", or leave it out and mention it under the prompt.
- Carry over every fact from the draft and the replies that the work needs. The prompt must stand alone: no "as discussed", no "the draft says". [User]
- Say what to do when something is missing, unreadable or unclear, such as leave it blank and mark it. [claude-blog-prompt-engineering-2026, anthropic-reduce-hallucinations]
- Name actions that need approval first: those that are destructive, hard to undo, or seen by others. Do not ask for approval of everything. [anthropic-gh-prompt-audit, claude-code-permission-modes]

## Wording

- Plain, exact words and the correct technical terms. Fix dictation slips by meaning: wrong homophones, filler, asides that are not part of the task. Where the speaker corrects themselves, the last version counts. [User]
- Replace vague quality words, such as "good", "robust" or "professional", with what they mean here. Drop them if nobody can say. [speckit-clarify]
- State requirements as requirements. "Try to" and "if possible" read as permission to skip. [anthropic-gh-prompt-audit]
- Normal volume. No capitals, no "critical", no threats. They make a rule spread too far. [claude-code-best-practices, anthropic-gh-prompt-audit]
- Say each thing once. Check that no two instructions pull against each other. [anthropic-gh-prompt-audit]
- Leave out "think step by step", "think hard", "double-check everything" and requests to print reasoning. Ask for evidence or a short explanation instead. [anthropic-gh-prompt-audit, anthropic-refusal-categories]
- Say what to do, not only what to avoid. Keep a ban that has a reason. [claude-blog-prompt-engineering-2026]
- Add examples only for a format or tone that is hard to describe, and only ones the user supplied or approved. [claude-blog-prompt-engineering-2026]
- Use headings or short labelled paragraphs. Keep XML tags for pasted material and long mixed content, with long documents first and the request last. [claude-blog-prompt-engineering-2026, anthropic-prompting-best-practices]
- Match the length to the job. A small edit needs a few lines.

## What done means

- List conditions that a person could answer yes or no by opening the result, counting, running a command or comparing with a named source. At least one must test whether the content or behaviour is right, not only that a file exists. [anthropic-define-outcomes, anthropic-gh-writing-rubrics]
- A metric alone invites shortcuts. Name the outcomes that would look fine and still be wrong. [claude-dev-rethinking-best-practices, paper-baitbench]
- Use the user's own measure where they gave one. Turn "it works" into the case that would show it does not.
- Name one concrete check rather than asking for general care. [anthropic-gh-prompt-audit]
- For factual work, tie each claim to its source and say how gaps are shown. [anthropic-reduce-hallucinations]

## Code: size the checks to the task [User]

| Task | Checks to ask for |
|---|---|
| Small edit: rename, typo, setting | The existing tests, or a search that shows nothing was missed, with the output shown. No new tests, no reviewer, no plan. |
| Feature or bug fix | All of the points below. |
| New tool, or work where a mistake is costly | All of the points below, plus one full run on real or held-back data, with the result compared to known answers. |

- Tests that would fail if the feature were broken. Name the situations and the expected result of each, edge cases and unchanged behaviour included. Ask to see new tests fail without the change, where that is possible.
- A bug review by a fresh agent that did not write the code. It gets the requirements and the change, reports only problems that affect whether it works, and shows how each one happens. The author checks each finding and fixes the real ones.
- The real output of the commands that were run. A statement that the tests pass is not proof.
- No new failures compared with a run before the change. Do not demand a fully passing suite unless you know it passes now.
- Never weaken, skip or delete a test to get a pass. If a test or a requirement looks wrong, stop and report it instead of working around it. [claude-dev-rethinking-best-practices, paper-impossiblebench]

## Building something: research, then a plan [User]

For an app, site, interface, feature, script or tool, though not for a bug fix, have the prompt say, before any code is written:

1. Read the user's files and the code the work touches. Then look at what exists, in proportion to the job: for a small feature, the project's own code and docs are enough; for something new, two or three open-source projects or established methods and the official docs of anything it may rely on. Stop when another search is unlikely to change the recommendation. Check the license and recent activity before reusing anything.
2. Use the tools already connected, and add one only if it clearly improves the result. Ask before adding one that runs code on the user's machine, needs a login, costs money, can write or send, or would see private data.
3. Keep facts (with their source), decisions for the user, and unknowns apart. Ask about each decision that would change the result, the most consequential first, with a recommendation.
4. Show a short plan with the goal, scope, exclusions, approach, tools and sources, and wait for the go-ahead.

Then finish the job, settle small reversible details alone, and end with what was built, what was checked and what is still uncertain. Leave all of this out for a small, clear edit.

## When the prompt will run on Claude Opus 5.6

This is the default target, in Claude Code, unless the user names another. These points apply to this model; for any other, open its guide.

- Add a model-specific line only when the draft calls for it. Claude Code already has its own instructions. [model-claude-opus-5-6]
- Hand over the whole job with a way to check it. Say what the full result includes and what to leave alone; ask for other work it notices to be listed, not done. [claude-dev-opus-5-6]
- Point to the sketch, photo or drawing itself where there is one. Do not describe it in words. [claude-dev-opus-5-6]
- It checks a lot by default. For a small fix, ask for the affected tests and one full run at the end, and no more. [claude-dev-opus-5-6]
- It writes briefly. Where nothing may be left out, say that the reader will not see the sources. [model-claude-opus-5-6]
- For a strict length limit, ask it to aim for about 70% of the maximum. When it edits the user's own text, ask for just under the limit instead. Skip this when the limit is loose, and never add it to a draft that is already complete. [model-claude-opus-5-6]
- For web pages and other visuals, ask outright for a polished look, and say who will see it. [model-claude-opus-5-6, claude-dev-opus-5-6]
- Time estimates assume that the model does the work. If people will, say so. [model-claude-opus-5-6]
- Thinking depth is set with the effort level, not with wording. Mention it under the prompt only if it matters. [model-claude-effort]
