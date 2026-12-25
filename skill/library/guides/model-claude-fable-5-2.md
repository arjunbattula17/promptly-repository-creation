---
title: "Prompting Claude Fable 5.2"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Fable 5.2, Claude Mythos 5.2"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write a Claude Fable 5.2 prompt for long autonomous work, refactoring, planning for other agents or final reports, or trim old rules that have piled up"
---
# Prompting Claude Fable 5.2

**Use when:** the prompt will run on Claude Fable 5.2 or Claude Mythos 5.2, above all for a long autonomous task, a refactor, a planner that directs other agents, or a final report for someone who did not follow the work, or when its old rules and notes have piled up.

## Rules
- If it stops early, tell it to carry on with everything that does not depend on the user's answer, and to work through ordinary obstacles such as errors, timeouts and failing tools before stopping. [Finish the whole task]
- Separate ordinary obstacles from deliberate ones. For a file marked not to be touched, withheld access or a safety guardrail, say to leave it alone, report it and look for another safe way. [Finish the whole task]
- When approving something, name the action, for example the migration and the database it may run on. Do not just write "continue" or "go". [Approvals]
- Make approval rules narrow. A rule that listed messages to people "outside this conversation" made the model hold back about half of its routine requests to colleagues. [Approvals]
- List the routine steps that need no approval. Telling it to act more freely is too vague. [Keep caution from piling up]
- Avoid "never" unless it is meant absolutely, because the model reads it that way. "Ask for approval before deleting files" leaves it able to act, while "never delete files" does not. [Keep caution from piling up]
- Remove or narrow stop conditions such as stopping at the first error, which can block independent work. [Keep caution from piling up]
- Delete old cautions whose reason is gone from memory, notes and instruction files. Rewrite the absolute rules that stay with their scope and reason. [Review prompts and harnesses designed for earlier models]
- To get structural improvement in code, say the model owns and maintains the codebase. To keep changes small, leave that out. [Say who owns the code]
- Do not combine an ownership line with a ban on cleanups and expect small changes. The ban did not cancel it in more than half of runs. [Say who owns the code]
- If the model starts too many subagents, first remove lines that tell it to delegate. Then state, in the subagent tool's description, what a subagent costs, when it is and is not worth it, and how to brief one. Otherwise leave this out. [Set expectations for subagents]
- When a person is following along, ask for a line of intent before starting, brief updates and a closing recap that makes sense alone. If it still goes quiet, ask for a one-line update every few tool calls. [Keep users informed during long turns]
- For final reports, describe the reader: intelligent, but has not seen the tool calls, reasoning or files. Ask for key points first, plain full sentences and no terms invented during the work. [Make reports easy to follow]
- Avoid hard style limits such as a maximum number of words per sentence. The model follows them closely and the prose turns choppy. [Review prompts and harnesses designed for earlier models]
- Change reply length by asking for it. Effort has little effect on it. [Calibrate effort]
- Remove "answer directly without deliberating" lines and lower the effort instead. They do not stop thinking at `medium` and above. [Review prompts and harnesses designed for earlier models]
- Do not ask for its reasoning to be written out in the reply. [Safeguard refusals]
- Add one change at a time and measure what it does and what it costs. [Where to start]

## Watch out
- Default and recommended starting effort is `high`, unlike Claude Opus 5.6, which starts at `medium`. Early stops are more common at `low` and `medium`. [Calibrate effort]
- Finish-the-task text, tested at `medium`: about half as many sessions ended with work that could have continued, output tokens rose about 30 percent, and endings that only list what remains were not removed. Keep a confirmation step for risky actions. [Finish the whole task]
- Ownership line, tested on small coding tasks: duplicated code was merged in about 75 percent of runs, against under 10 percent without it. Output tokens rose about 70 to 80 percent, unrequested changes appeared, and closing summaries often left out small ones. [Say who owns the code]
- Opening and recap text: about 20 percent more output tokens per task. [Keep users informed during long turns]
- A large token budget written into the prompt raised spending on coding tasks at `high` and `xhigh` with no better performance. [Review prompts and harnesses designed for earlier models]
- The Opus 5.5 "treat that answer as done" lines made this model far less likely to point out its own earlier mistakes at `high` effort. [Review prompts and harnesses designed for earlier models]
