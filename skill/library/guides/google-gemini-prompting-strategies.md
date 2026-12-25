---
title: "Prompt design strategies (Gemini API docs)"
url: https://ai.google.dev/gemini-api/docs/prompting-strategies
fetch_url: https://aistudio.google.com/docs/prompting-strategies.md.txt
publisher: "Google"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "Google Gemini 3 and Gemini 4 models"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write a prompt that will run on a Gemini model, or decide how independent, careful and talkative an agent should be"
---
# Prompt design strategies (Gemini API docs)

**Use when:** the finished prompt will run on a Gemini model. The list of agent behaviours near the end is useful for any agent prompt.

## Rules
- State the goal precisely and briefly, without persuasive wording, and define any term that could be read in two ways. [Core prompting principles]
- Put essential limits, the role and the output format at the very beginning, unless there is a long document. [Core prompting principles]
- With a long document or a lot of code, put that material first and the request at the very end, joined by a phrase that points back to it. [Core prompting principles]
- Choose XML-style tags or Markdown headings to separate the parts, and keep to one of them. [Core prompting principles]
- Ask outright for a detailed or conversational answer if you want one. Gemini 3 answers briefly by default. [Core prompting principles]
- Include a few specific and varied examples in one consistent format. Too many make the model copy them too closely. [Zero-shot vs few-shot prompts]
- To get one label from a fixed set, phrase the request as a multiple choice question. [Prompt iteration strategies]
- Paste the source text and tell the model to answer from it alone when general knowledge would give a generic answer. [Add context]
- Split a complex job into one prompt per instruction, a chain of steps, or parallel parts whose results are combined. [Break down prompts into components]
- Do not ask for the reasoning steps in the reply. The model already thinks internally. [Enhancing reasoning and planning]
- For an agent, settle these points in words: how closely to analyze before acting, whether to stick to the plan when results contradict it, how long to keep trying after an error, which actions count as risky, when it may assume and when it must ask, how much to report, and how exact the result has to be. [Agentic workflows]
- If a prompt keeps missing, try other wording, a similar task that gives the same result, or another order of the parts. [Prompt iteration strategies]

## Watch out
- Written for Gemini. It says to always include examples, and that a prompt without them is likely to be less effective. Anthropic's guides use examples only where a format or tone is hard to describe (claude-blog-prompt-engineering-2026), so follow those for Claude.
- It suggests asking the model to think very hard on heavy reasoning problems. For Claude, use the effort setting instead (claude-code-best-practices).
- Its long agent template was evaluated on agent benchmarks, but the page gives no figures.
- The advice on temperature is out of date on the page itself, which says that Gemini 4 and several Gemini 3 models ignore that setting.
- The page moved: the ai.google.dev address now redirects to aistudio.google.com.
