---
title: "Prompt Audit - Finding and Fixing Dated Prompting Patterns"
url: https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md
fetch_url: https://raw.githubusercontent.com/anthropics/skills/main/skills/claude-api/shared/prompt-audit.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Finding the gaps"
when: "Improve an existing prompt, CLAUDE.md, skill or tool description, or check a finished draft for wording that current Claude models handle badly. Best single guide in this group for Opus 5.6"
---
# Prompt Audit - Finding and Fixing Dated Prompting Patterns

**Use when:** improving a prompt, CLAUDE.md, skill or tool description that already exists, or checking a finished draft for wording that current Claude models handle badly.

## Rules
- Judge each line by one question: could the model already know this? Keep what you alone can supply (audience, product, environment facts, quality bar, reasons, hard judgment calls). Cut restated defaults such as being accurate and helpful. [Step 3]
- Do not shorten for its own sake. A short prompt that omits context gives generic output; the harm comes from specific outdated instructions, not from length. [What not to flag, 1-2]
- State constraints at normal volume with the reason beside them. Capitals, repeated "critical" labels and "must" make current models over-apply a rule, and several of them together carry no signal. [1a]
- Remove hedges from real requirements. "Try to" and "if possible" are read literally as permission to skip. [1a]
- Replace general caution ("be extra cautious", "mistakes are costly") with the risky action and its consequence, such as records that cannot be restored. [1a]
- Describe the behaviour you want instead of the trait you fear: "length the question needs" beats "don't be too verbose". [1a]
- Leave out "think step by step", scratchpad and thinking tags, "think harder" and "plan before acting" on thinking models. Depth is set with the effort level, and the tags make the model write its reasoning twice. Asking it to tell the user its plan before starting is different and fine. [1b, 1h]
- Never ask the model to print its internal reasoning. On Opus 5, 5.5 and 5.6, Sonnet 5.5 and 5.6 and Fable 5, 5.1 and 5.2 this can trigger a refusal. Ask for a short explanation of the answer instead. [1b]
- Prefer length described by reader need over a numeric cap. Keep a hard word or character limit only where something rejects or cuts longer text. [1b, 1f, 1h]
- For judgment work, give the outcome, the constraints and how to verify. Use numbered steps only where the order truly matters. [1c]
- Keep exact scripts for fragile work where only one sequence is safe: destructive commands, auth flows, compliance steps. [What not to flag, 3]
- Turn long "never do X" lists into a statement of what good looks like. Keep a prohibition if it has a stated reason, encodes a business rule, or blocks a failure you have seen on this model. [1c, 1e]
- Give several deliberately varied examples and label them illustrative. One perfect example gets copied for length, tone and structure. [1c]
- Use prose for behavioural guidance so the "because" stays attached; keep bullets and tables for reference data. The prompt's format leaks into the output. [1c]
- Say each rule once, in the right place. One short recap of the key constraints at the end is fine; scattered repeats are not. [1c, What not to flag, 10]
- State every requirement a grader would check, but do not mention grading or hidden tests. [1c]
- Drop strategy tips next to task rules. Test: if removing the sentence changes neither what is allowed nor how success is measured, delete it. [1c]
- Write current rules as if they always existed. Words like "now" or "no longer" point at a version the model never saw. [1d]
- When many narrow exceptions pile up, write the principle behind them and give a way to check the work, such as a test to run. [1d]
- Leave out orders to stay silent ("don't narrate", "no interim updates"); current models already say little while working. If updates are wanted, say when. [1d]
- Do not state time, token or budget limits that may not be real; the model can cut its work to fit them. [1d]
- Tie approval rules to named destructive, irreversible or outward-facing actions with the reason. A blanket "ask before any change" makes the model stop on routine work. [Group 2]
- Check instructions against each other. When two rules conflict, current models often settle on the more cautious one, even if it is not the one meant. [Group 2]
- Point style rules at a scope (replies to me, commit messages, docs). An unscoped style rule reaches everything the model writes. [1i]
- In tool descriptions, do the opposite of trimming: at least 3-4 sentences on what it does, when to use it, when not to, parameters and what it does not return. Keep worked examples and scolding out. [Group 3]
- Test a removal by behaviour on real tasks, not by asking the model if it needs the line. If a cut makes things worse, add back the shortest form that works. [Step 7]

## Watch out
- Written as an audit procedure for existing files. The rows on API parameters, prefill and forced tool use apply to API callers, not to prompts typed into Claude Code.
- On Opus 5, 5.5 and 5.6 it says to remove generic "double-check your work" lines, and on the last two to re-test afterwards. Opus 5 checks its own work and the later sections build on it. A named check that tool results would not show stays, and so does a check against written completion criteria. Fable 5.1 keeps generic checks; coding agents on Sonnet 5.5, Sonnet 5.6 and Haiku 5.5 get a specific one, under conditions such as effort level. [1d]
- Row 1h (Opus 5.6 additions) is for an application's own prompts, "not on Claude Code's configuration files".
- On Opus 5.6 a rule such as sacrificing grammar for brevity is followed literally and makes replies much harder to read. A bare "be concise" adds little there. [1i]
- It is guidance, not a measurement: the audit itself runs no code and says every change is a hypothesis until tested. [Step 7]
