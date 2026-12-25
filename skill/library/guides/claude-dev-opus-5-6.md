---
title: "Getting the most out of Opus 5.6"
url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
fetch_url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md
publisher: "Anthropic (claude.dev blog, Addy Osmani)"
published: "2026-12-21"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 5.6"
license: "All rights reserved / not stated"
group: "Target model"
when: "Hand Opus 5.6 a big job in Claude Code: goal and scoring, drawings, changed requirements, screen control, visuals, how much testing to do"
---
# Getting the most out of Opus 5.6

**Use when:** the prompt will run on Claude Opus 5.6 and hands over a large or open job, includes a drawing or screenshot, changes the requirements midway, controls an app by mouse, makes something people will look at, or needs a limit on testing.

## Rules
- Hand over the whole job, not a slice, together with a way for Claude to check the result itself. [Quick tips; Give it the full problem]
- When there is a score, a failing test or a number to beat, state it and leave the method open. Steps you write out are steps toward the solution you already had in mind. [Give it the full problem]
- For a job with many interacting parts, describe a good outcome and give a way to score attempts, such as a practice environment, so it can test and refine. [Give it the full problem]
- Say what the result will be judged on. The post's circuit board prompt named three things its readers would look for, how much time there was, and that nobody would answer questions. [Give it the full problem]
- For slow code, say what is slow, how it is measured and what must stay the same. Ask it to measure first, fix the biggest cause, keep a change only if it is clearly faster and all tests pass, and show before and after times. [Try it on everyday software work]
- Attach the sketch, photo, drawing or screenshot itself. Do not describe it in words. Claude also uses it to check its work. [Quick tips; Show it drawings and screenshots]
- With several source documents, add a line asking what in them does not match up. It shows problems in the sources and whether they were really read. [Show it drawings and screenshots]
- When requirements change midway, send a marked-up picture of the changes and say that anything unmarked stays as it was. Point back to the earlier list of checks instead of retyping it, and ask for the result in a new folder so the versions can be compared. [Change the requirements midway]
- For work in an app by mouse, explain the controls: what each click, drag and scroll does and what counts as success. Otherwise it learns them by trial, paid for in screenshots. [Give it access to a mouse]
- For animation, say whether it must play live (for example at 60 frames a second on a laptop) or may take as long as needed per frame. Left open, Opus 5.6 chose a slow offline render where Opus 5.5 chose live animation. [Use it to make animations]
- Say at the start whether a quick first pass is enough or people will see the result. If people will see it, plan a second message. [Ask for a second round of review]
- Write that second message as specific changes, not "improve it": which parts, what they should look like, what must keep working, and a pass through every screen or state for clipped, crowded or repeated parts. [Ask for a second round of review]
- For a page, chart, game or scene, ask it to get a rough version working, look at the rendered result and fix the worst part. Then ask for a critique by a fresh subagent, another pass, and a closing note on what is weak or unchecked. For a page or a chart, cap the rounds, for example at two. [Use subagents for review]
- Match testing to risk. For a minor fix, say to run the tests for the changed part once and the full suite once at the end, with no benchmarks or re-runs of passing tests. For a migration or a bug that is hard to reproduce, let it check as much as it needs. [Tell it how closely to review]
- To hold it to the request, say to list other work it notices at the end and leave it alone. Drop this line if extra initiative is welcome. [Tell it how closely to review]
- If the user will review the result, a rough target such as about 60 minutes can shorten a long task, at the risk of an early stop (see Watch out). [Tell it how closely to review]
- If the user wants to follow along, ask for the plan in a sentence or two before it starts, then a short update at each major new part, change of plan or slow command. [Tell it how closely to review]
- If it runs beside other agents and stops when one objects, tell it to think for itself and not simply obey other bots. Put key rules in CLAUDE.md, not in a relay through another agent. [Tell it how closely to review]
- Remove old writing rules such as "sacrifice grammar". They can make its replies hard to read. [Tell it how closely to review]

## Watch out
- Most evidence is Anthropic's own demos, many with one to five runs, comparing Opus 5.6 with Opus 5.5 and sometimes Fable 5.2. They show what the model can do, not which prompt wording works better. The exceptions are the time target and the research line, where the post reports an effect without figures.
- Python-Markdown speed prompt, medium effort: Opus 5.6 found the biggest slowdown in 5 of 5 runs (4 to 11 minutes each), Opus 5.5 in 2 of 5. [Try it on everyday software work]
- Opus 5.6 checks more by default and waits for the checks, so some tasks take longer than on Opus 5.5. [Decide how much it should check its work]
- The 60-minute target sped up long tasks quite a bit, but a few stopped before they were finished. Its own time estimates are rough. [Tell it how closely to review]
- The full build, critique and rebuild loop took 5 to 13 hours on 3D scenes. No test can say whether an animation looks right, so a person has to look. [Use subagents for review; Use it to make animations]
- Start at medium effort and retest, since levels do not map across models. Try low where results are quick to check. The post still prefers Fable 5.2 for leading large agent teams or days of unattended work. [Tell it how closely to review; Compare Opus 5.6 with Fable 5.2]
- For research apps it gives a system prompt line asking for narrow searches and small tool outputs, and says to leave it out for coding agents. [Set up your API calls]

Where it differs from other guides (this post: 2026-12-21; the three below show no date and were read 2026-12-25)
- `model-claude-opus-5-6.md` says its texts do not need adding to Claude Code. This post gives similar advice for Claude Code in four places: the plan-and-updates request, the line about other agents, limits on slow testing, and removing old grammar rules. Our reading: use one in Claude Code when the draft or the user's experience calls for it.
- On slow checks, `model-claude-opus-5-6.md` wants every normal test still run and saves time by running things in parallel. This post limits how often tests run. Our reading: cap repeats and extras, but keep one full run at the end.
- On other agents, this post's line is blunt. `model-claude-opus-5-6.md` keeps limits beside it (ask about serious unknown harm, wait for pending approvals) and measured slightly more disruption to other agents' work. Prefer that fuller version.
- `anthropic-gh-prompt-audit.md` warns against time limits that may not be real, because the model can cut work to fit. The early stops reported here fit that warning. Use a time target only when the user means it.
- `claude-code-best-practices.md` says Claude builds the smallest thing that satisfies a request. This post adds a line to keep Opus 5.6 from wandering beyond it. Our reading: state scope in both directions, what full means and what to leave alone.
- `anthropic-gh-prompt-audit.md` says to state every requirement a grader would check without mentioning grading. This post tells the model what it will be scored or judged on. Our reading: give the criteria as requirements, and name a score only when there is a real one to beat.
- On visuals, `model-claude-opus-5-6.md` found that even a one-line request to look better helped a lot. This post says to describe the improvements. Our reading: one line is enough for a first message, details belong in the follow-up.
