---
title: "Prompting Claude Sonnet 5.6"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Sonnet 5.6"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write a Claude Sonnet 5.6 prompt that must limit questions, unrequested changes or web searches, or that asks for reports, web page edits or handoff summaries"
---
# Prompting Claude Sonnet 5.6

**Use when:** the prompt runs on Claude Sonnet 5.6, for example as a cheaper main model or a subagent. Covers agents that ask too much or change too much, long web research, web page edits, final reports, fixed personas and formats, and summaries for handoff.

## Rules
- Run the existing prompt first and add wording only where the problem appears. [introduction]
- Start at `medium` effort. Try `low` when cost comes first, and `max` last. Lower levels check their work less. [Calibrate effort]
- If it asks too many questions, tell it to finish the whole task, pick the most sensible option for unclear details and say what it picked, and stop only before a risky or hard-to-undo step that has not been approved. [Limit questions and unrequested changes]
- If it also makes changes nobody asked for, add a second instruction right after that one: make the smallest change that fully does the job, answer a question without changing anything, and suggest extra changes or messages rather than making them. [Limit questions and unrequested changes]
- For web research, ask for a few searches at a time and for the answer once each part of the question has a good source, without re-checking known facts. [Limit long web research]
- When an answer is hard to find and the model gives up early, raise the effort. A time limit in the prompt can also make it stop early. [Limit long web research]
- For edits to an existing web page, ask it to publish first and then run one short check of only what changed. Skip the check for simple wording or color changes. Keep testing first for high-stakes work, or when the user asks for it or reports a fault. [Speed up webpage edits]
- To see a plan and updates, ask for one or two sentences before it starts and a short note at each major new part, change of plan or slow step. [Ask for progress updates]
- For final reports, ask for every change made and anything important that failed, was assumed, or was not read or tested. Say that only what tool results show may be stated as fact. [Ask for complete final reports]
- For agents that have a memory tool and can be interrupted, ask it to save each action that changes something, with its exact result and any ID, before the next tool call, and not to repeat actions its notes list as done. [Save progress to memory]
- When asking for a summary of a coding session, say to keep every file path and name word for word, along with what was done or decided and what was tried without result. [Keep file paths in summaries]
- When asking for a summary of a long chat, say to keep every fact, preference and decision the user gave, and set a word limit that is met by cutting finished tasks first. [Keep early details in summaries]
- If a format or persona must hold, put the rules in the system prompt and say they last for the whole conversation, even when a user argues or claims an exception was approved. [Reinforce system prompt rules]
- Re-read old formatting rules, because this model follows them very closely. With one sample prompt for less Markdown, it almost never used a list unless asked. [Review formatting instructions]
- If document citations go missing, look for a rule that bans tags, footnotes or markup. Remove it, or add that it covers only the text the user reads and that citations are still wanted. [Restore missing citations]
- If speed matters most, use `low` effort and end the system prompt with a request for minimal thinking. Exempt multistep arithmetic, and ask for a complete reply and for missing information to be looked up. [Reduce thinking]
- Remove requests to write reasoning in the reply. [Handle safeguard refusals]

## Watch out
- The "finish without asking" text also made the model guess when it should have asked, make some unrequested edits and use more tokens. The two paragraphs together helped on office tasks and less on coding, and sometimes led it to skip small fixes the user wanted. [Limit questions and unrequested changes]
- Web research text: no more overflow errors, and at least 30 percent fewer web calls and input tokens. The page suggests it as an addition to a long system prompt. [Limit long web research]
- Publish-first text: the median wait fell about 40 percent at `medium` effort and about 50 percent at `high`, but about 1 in 10 edits had to be published more than once. Do not use it for spreadsheets or contracts, where similar wording led to more errors. [Speed up webpage edits]
- Plan and update text: about 8 percent more output tokens. In a chat it can produce a plan even for a basic question, so leave it out there if that is too much. [Ask for progress updates]
- Minimal thinking text: thinking tokens fell by more than half on chat and coding tasks, but replies can lose thoroughness, and long logic problems and strict formatting rules can come out less accurate. [Reduce thinking]
- Memory text: about 8 percent more requests, and notes were more likely to be out of date. [Save progress to memory]
- Report text: reports were about 20 to 25 percent longer, measured on office tasks. [Ask for complete final reports]
- Persona text: rules held in about 90 percent of conversations, against about 60 percent with a short system prompt alone. [Reinforce system prompt rules]
- The chat summary prompt can drop file paths, so do not use it for coding. [Keep early details in summaries]
- The page is written for applications that set their own system prompt. Its results are Anthropic's tests on this model.
