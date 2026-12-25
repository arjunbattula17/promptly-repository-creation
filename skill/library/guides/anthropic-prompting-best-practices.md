---
title: "Prompting best practices"
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
fetch_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Writing or repairing almost any prompt for a current Claude model; read this first, then the guide for the model or the task"
---
# Prompting best practices

**Use when:** Writing or repairing almost any prompt for a current Claude model; read this first, then the guide for the model or the task.

## Rules
- State the output, format and limits you want outright. If you want more than the minimum, ask for it; do not hope Claude infers it from a vague line. [Be clear and direct]
- Test the draft by imagining a colleague with almost no context following it. Fix whatever would confuse them. [Be clear and direct]
- Use numbered steps or bullets when the order or completeness of the steps matters. [Be clear and direct]
- Give the reason behind a rule. Claude can generalize from a reason (text will be read aloud, so no ellipses) better than from a bare ban. [Add context to improve performance]
- Add 3 to 5 examples when format, tone or structure must match. Make them close to the real case, varied enough to cover edge cases, and wrapped in `<example>` tags. [Use examples effectively]
- When a prompt mixes instructions, context, examples and input, put each kind in its own consistently named XML tag, and nest tags where the content nests. [Structure prompts with XML tags]
- Set a role in one sentence if the task benefits from a focus or tone. The page places it in the system prompt. [Give Claude a role]
- With 20k+ tokens of material, put the documents at the top and the question and instructions at the end. Tag each document with its source. [Long context prompting]
- For long-document work, ask Claude to pull the relevant quotes first and then do the task from them. [Long context prompting]
- Say what the output should be, not what to avoid: ask for flowing prose paragraphs instead of banning markdown. [Control the format of responses]
- Write the prompt in the style you want back. Less markdown in the prompt can mean less markdown in the answer. [Control the format of responses]
- Use an action verb when you want action. "Change this function" gets edits; "can you suggest changes" may get only suggestions. If you want advice only, say not to edit. [Tool usage]
- Say when a tool should be used in plain words. Drop "CRITICAL: You MUST" and "if in doubt, use" wording. The page reports that it can cause overtriggering on Claude Opus 4.5 and 4.6. [Tool usage; Overthinking and excessive thoroughness]
- Prefer a general instruction to think a problem through over a hand-written reasoning plan. If you show a worked example, give the problem, the method and the expected answer. [Prompt for better reasoning]
- Name the check to run before finishing, such as specific test criteria. This helps most on coding and math. Leave it out for Claude Opus 5. [Prompt for better reasoning]
- For agent work, say which actions need confirmation: deletions, force-pushes, anything other people will see. Say that obstacles are not a reason to bypass safety checks. [Balancing autonomy and safety]
- For work across several context windows, use the first to set up tests, scripts and a to-do list. Keep test status in structured form and progress in plain notes and git, and tell later sessions which files to read first. [Workflows across multiple context windows; State management best practices]
- In a harness that compacts context, such as Claude Code, consider saying so, so Claude does not wrap up early as the window fills. [Context awareness and multiwindow workflows]
- For research, define what counts as an answered question and ask for checks across sources. For hard questions, ask for competing hypotheses with confidence levels. [Research and information gathering]
- If subagents are overused, say when they are warranted (parallel, isolated or independent work) and when to work directly (single-file edits, sequential steps). [Subagent orchestration]
- For coding, ask for a general solution that works on all valid inputs, not only the tests, and ask to be told if a test or the task is wrong. [Avoid focusing on passing tests and hardcoding]
- If you want a summary after tool work, ask for it. The latest models may go straight to the next action. [Communication style and verbosity]
- For questions about a codebase, require reading the named files before making claims about them. [Minimizing hallucinations in agentic coding]
- For frontend work, give a specific direction for type, color, motion and background, or the result can drift to generic defaults. [Frontend design]
- If the draft is for an agent that handles payments, account numbers, customer records or figures others rely on, use the ready-made block on the source page word for word. It forbids the agent to send any payment itself, so if the agent is meant to pay, leave out the two sentences the page names and have a person approve each payment. [Payments, account numbers, and financial records]
- If people may ask the application about medicine doses, copy the dosing block for the model in use word for word. [Medication dosing]

## Watch out
- The page says to treat a technique that names a model as measured on that model only. Overexploration, overengineering, risky actions and heavy subagent use are described for Claude Opus 4.6 (overengineering also for Opus 4.5, subagent use also for Opus 5). Add the overengineering and subagent fixes only if you see the problem. Do not wait for a harmful action before adding confirmation rules.
- Putting the query at the end improved response quality by "up to 30 percent in tests", mostly on complex multi-document input.
- Do not ask for visible chain of thought, for example in `<thinking>` tags, on models with safety classifiers. They may decline. The page tells you to use adaptive thinking instead.
- Self-check instructions cause over-verification on Claude Opus 5, which adds tokens and latency.
- Strict anti-markdown prompts can remove structure the content needs. The page warns about Claude Fable 5.1 and Claude Sonnet 5.6.
- Prefilling the last assistant turn returns an error on Claude 4.6 and later. This is an API matter and does not arise in Claude Code.
- Only Claude Sonnet 4.5 and Claude Haiku 4.5 track their remaining context, so do not write a prompt that relies on another model knowing its budget.
