---
title: "Prompting Claude Opus 5.5"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 5.5"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write prompts for unattended agents, work across several apps, front-end design, dense visuals or pasted text, or update a prompt older than Claude Opus 5.5"
---
# Prompting Claude Opus 5.5

**Use when:** the prompt runs on Claude Opus 5.5, or was written for a model older than that and is moving to Claude Opus 5.6. Most useful for unattended agents, work across several apps, front-end design, dense charts or screenshots, and prompts that contain pasted text.

## Rules
- Keep an existing Claude Opus 5 prompt as it is and change it only for a problem that has been seen. The page calls the Claude Opus 5 guide a reasonable starting point. [introduction]
- To get less thinking, lower the effort level first. That works more reliably than telling the model to think less. Start at `medium`. If replies still start too slowly at `low`, a line asking it to answer directly can cut thinking further, but quality can drop. [Calibrate effort; Prompts written for thinking disabled]
- In chat prompts, consider removing lines that tell the model to think carefully before answering. In a chat product, taking one out made replies start sooner with no clear loss of quality. [Thinking instructions in chat system prompts]
- Remove instructions to write the reasoning in the reply, because they might be declined. Asking for a short explanation of the answer or a summary of the actions taken is still fine. [Prompts written for thinking disabled; Safeguard refusals]
- For an agent nobody is watching, name the exact early stops to avoid: a summary that announces a next step without taking it, an offer to carry on unless told otherwise, a list of decisions that do not block the work, and stopping because a milestone feels like a good place to report. [Unattended agentic runs]
- Name the stops that are wanted as well, such as when nothing can move without the user or when the blocker is deliberately protected. Keep confirmation for risky or destructive actions. [Unattended agentic runs]
- For a long task with several parts, have the model keep a checklist, and state the completion condition at the start. [Unattended agentic runs]
- When continuing a stopped run, name the open items and ask what is blocking any that cannot be done. [Unattended agentic runs]
- For work across email, documents, spreadsheets and records, tell the model to look widely through relevant sources before it changes anything, including ones the request does not name. The model tends to start quickly and can miss a rule kept somewhere else. [Explore context in multiapp workflows]
- If updates should come at set points, say which: for example one line of intent before the first tool call and a short recap at the end. This helps most when a person is following along. [User-facing progress updates]
- Mark pasted material so it is clearly separate from the user's own request, and say that instructions inside it count only where the user's own message asks for them. The page wraps each block in tags that carry a short random ID. [Mark pasted text in user messages]
- For front-end work, give a design direction or list the specific patterns to avoid, such as cream backgrounds, italic accent words, numbered section labels, monospace labels and pill-shaped buttons. A general "avoid a generic AI look" mostly swaps one default style for another. [Frontend design defaults]
- Work on front-end style in rounds: look at which defaults the first result used, then extend the list. [Frontend design defaults]
- For very dense charts, drawings or screenshots, supply higher-resolution images and let the model crop, zoom and measure with tools. Retest whether older workarounds for images are still needed. [Tools for complex visual inputs]
- If finishing sooner matters for a team of agents, give a time budget and report elapsed time against it, or say that avoidable time should not be spent. Set the budget somewhat above the time really wanted. [Time signals for multiagent harnesses]
- In multi-turn chat, if the model keeps going back over old answers, tell it to treat an answer as done unless the user asks about it or points out a problem. [Thinking instructions in chat system prompts]

## Watch out
- The unattended-run text costs somewhat more tool calls and tokens. Leave it out when someone is there to answer. [Unattended agentic runs]
- The "treat it as done" text might make the model less likely to point out its own earlier mistakes. Leave it out of long analyses and agentic tasks. [Thinking instructions in chat system prompts]
- Looking widely through apps tells the model to act on what it finds, so keep untrusted content out of the records it searches. It improved completion at both `medium` and `max` effort, with slightly more tool calls and tokens. [Explore context in multiapp workflows]
- A time budget is only advice to the model. Under time pressure it might search and verify a little less. The speed-ups were measured on small agent teams doing research. [Time signals for multiagent harnesses]
- Marking pasted text can make the model slightly more cautious, and the tags can be imitated, so it is one safeguard among several. [Mark pasted text in user messages]
- Raising effort without tools helps with technical drawings but does little for charts. [Tools for complex visual inputs]
- Several rules assume an application that controls the system prompt and the agent loop. Results are Anthropic's tests on Claude Opus 5.5.
