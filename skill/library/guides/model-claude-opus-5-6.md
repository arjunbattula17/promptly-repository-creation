---
title: "Prompting Claude Opus 5.6"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Claude Opus 5.6"
license: "All rights reserved / not stated"
group: "Target model"
when: "Tune a prompt that will run on Claude Opus 5.6: agentic coding, research, long documents, visuals, strict word limits, calculations or time estimates"
---
# Prompting Claude Opus 5.6

**Use when:** the finished prompt will run on Claude Opus 5.6, above all for agentic coding, research over many sources, long written work, web pages and other visuals, strict length limits, calculations or time estimates.

## Rules
- Start from the prompt that already works on Claude Opus 5.5 and add wording only for a problem that has been seen. Do not load a prompt with every fix on this list. [introduction]
- To control how hard the model thinks, change the effort level. Start at `medium`, the default, and compare other levels, including `low`, on the real task. The level names do not mean the same amount of thinking as on Claude Opus 5.5. [Calibrate effort]
- For research or document tasks (not coding) that read too much, ask for narrow searches and small outputs, widening only when the first look finds nothing. Also say that the reader sees only the final answer, so findings left out of it are lost. [Keep research focused]
- For agentic coding, the model may start using tools before it says what it will do. If the user wants the plan first, ask for one or two sentences of plan, then short updates when a major part starts, the plan changes or something slow is launched. [Ask for progress updates]
- If an agent stops too often to ask, say which kinds of thing it should settle alone. Tell it to check warnings from other agents, notes and its own old plans rather than obey them, to finish the request, and to report minor side effects instead of stopping. Keep three limits in the same text: ask first about serious harm the user does not know about, wait when an approval is pending, and still refuse requests that could harm people. [Reduce unnecessary check-ins]
- If an action always needs approval, even after the user says go ahead, write that as an explicit rule. Enforce it outside the prompt too, because a prompt is not a guarantee. [Reduce unnecessary check-ins]
- For work with slow tests, builds or scripts, ask for independent parts to run at the same time and for the model's own check scripts to finish in about a minute unless a reliable answer needs longer. Say in the same breath that every normal test still has to run, and that saving time must not overload the computer, damage the project or make results less reliable. [Speed up slow commands]
- The default writing is more concise than on Claude Opus 5.5. For detailed work such as a legal review, say the document is the full record, that no point may be dropped to save space, that there is no length target, and that only the summary should be short. Add this only when that detail is needed. [Ask for full detail in written work]
- If the writing is hard to follow, first delete old style rules, such as ones that tell the model to drop grammar to be brief. Removing them made its writing more natural. [Make writing easier to follow]
- For a strict word or character limit, tell the model to aim for about 70% of the maximum. When it edits the user's own text or fills in a form or application, tell it to stay just under the limit instead. Skip this when the limit is loose. [Keep replies within a word limit]
- Say whether a length limit covers one reply or the whole conversation, and that safety information may go over it. [Keep replies within a word limit]
- When the answer is a bare number, tell the model to work it out step by step in its thinking or with a tool before answering. At `low` and `medium` effort it occasionally skips steps and gets the number wrong. [Have the model work out calculations]
- If quotes or code blocks break bulleted lists, ask for the block to be indented under its bullet. [Keep quotes and code blocks under their bullets]
- For web pages, artifacts, illustrations and 3D scenes, ask for polish outright, because the model keeps visuals simple by default. Even a one-line request to make them look better changed the result a lot. Put it in the message that asks for the work. [Ask for more polished visual work]
- To get a time estimate, just ask for one, for a single task or a whole roadmap. If people will do the work, say so, because the estimate usually assumes the model does it. [Ask for time estimates]
- Do not ask the model to write its reasoning out in the reply. Such a request can be refused. [Handle safeguard refusals]

## Watch out
- The page says its patterns are for applications that call the API directly. Claude Code builds its own prompts, so these texts do not need to be added to Claude Code itself. [introduction] Our reading, not the page's: in a prompt typed into Claude Code, use a rule only when the draft calls for that behavior.
- The page's sample texts mostly go in the system prompt. The visual polish line goes in the user message. The slow-command reminder works best as a system message sent after a slow command (about 15 percent less time, with slightly higher cost), and less well in the system prompt (about 8 percent). [Speed up slow commands; Ask for more polished visual work]
- Focused research text: cost fell 10 to 33 percent on document and research tasks, but scores dropped slightly on web research and workflow evaluations. Not recommended for coding. [Keep research focused]
- Plan-first text: about 10 percent more output tokens. [Ask for progress updates]
- Fewer check-ins text: little change in cost, but the model followed some system prompt and tool instructions less often, and was slightly more prone to disrupting the work of other agents. Test it on tasks where the model should stop. [Reduce unnecessary check-ins]
- Full-detail text: legal and research replies got 25 to 35 percent longer and 15 to 25 percent more expensive. [Ask for full detail in written work]
- The 70% rule left most replies about 20 percent under the limit. [Keep replies within a word limit]
- The visual polish line used about 15 to 40 percent more output tokens and took considerably longer. [Ask for more polished visual work]
- Some biology, security, cryptography, mathematics and LLM pretraining requests can be refused, including some harmless ones. The page does not suggest rewording these. It points to verification programs for biology and security, which do not lift the cryptography and math refusals, and to retrying on another model. [Handle safeguard refusals]
- For API callers: change the system prompt in new conversations only. Once a conversation has started, put new instructions in a new message, because editing the system prompt can return an error. [Where to start]
- All results are Anthropic's own tests on this model.
- For a prompt written for a model older than Claude Opus 5.5, read the Opus 5.5 guide first. [introduction]
