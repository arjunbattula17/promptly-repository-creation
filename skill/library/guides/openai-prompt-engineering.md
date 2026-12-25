---
title: "Prompt engineering (OpenAI API docs)"
url: https://platform.openai.com/docs/guides/prompt-engineering
fetch_url: https://developers.openai.com/api/docs/guides/prompt-engineering.md
publisher: "OpenAI"
published: "not shown"
read: 2026-12-25
scope: model-specific
models: "OpenAI GPT-6.3 Astra and other OpenAI models"
license: "All rights reserved / not stated"
group: "Target model"
when: "Write a prompt that will run on an OpenAI model, or a developer message for an application built on one"
---
# Prompt engineering (OpenAI API docs)

**Use when:** the finished prompt will run on an OpenAI model, or is a developer message for an application that uses one.

## Rules
- For GPT-6.3 Astra, describe the result you need, how to verify it, and which decisions the model may make alone. [Prompting current models]
- Decide how much to spell out by model type. A reasoning model works well from a goal and high-level guidance; other GPT models need explicit instructions for the exact output. [Prompting reasoning models]
- Order a developer message as identity (purpose and style), instructions (what to do and never do), examples, then context. Put context that changes per request near the end. [Message formatting with Markdown and XML]
- Use Markdown headings for sections and XML tags to mark where supporting material begins and ends. [Message formatting with Markdown and XML]
- When examples are used, show a varied range of inputs, each with the output you want. [Few-shot learning]
- Supply data the model cannot know, and say so if the answer must stay within the material you supply. [Include relevant context information]
- For coding, state the agent's role, show how to use its tools, and name the tests to run. Ask it to check that a patch was really applied, because a tool may report success on a failure. [Coding]
- For a web interface in an existing codebase, cover visual standards, spacing and type, the states of each control (hover, empty, loading), accessibility, and where files go. Name any library the project requires. [Front-end engineering]
- For long agent tasks, ask for a plan from start to finish, an explanation of notable tool calls, and a task list that tracks progress. [Agentic tasks]
- Keep prompts that run in production in version control with sample inputs and tests, and check them again after a model change. [Prompt engineering; Version prompts in code]

## Watch out
- Written for OpenAI models and the OpenAI API. Message roles and settings do not carry over to a prompt typed into Claude Code.
- Its sample text that tells an agent to keep going until everything is resolved, and to plan extensively, conflicts with current Claude advice, which is to give a check to pass instead (claude-code-best-practices).
- The front-end sample prompt names GPT-5, so parts of the page are older than the model it recommends.
- No measured results are given.
- The page moved: the platform.openai.com address now redirects to developers.openai.com. The separate GPT-6.3 guide it links to was not read.
