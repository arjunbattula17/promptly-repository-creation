---
title: "Writing effective tools for agents, with agents"
url: https://www.anthropic.com/research/writing-tools-for-agents
fetch_url: https://www.anthropic.com/research/writing-tools-for-agents
publisher: "Anthropic"
published: "Sep 11, 2025"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Draft prompts that ask for a tool, MCP server or CLI an agent will use, or write realistic test prompts for one"
---
# Writing effective tools for agents, with agents

**Use when:** drafting prompts that ask for a tool, MCP server or CLI that an agent will use, or writing realistic test prompts for one

## Rules
- Ask for a few tools built around real workflows, not one wrapper per API endpoint. [Choosing the right tools]
- Prefer tools that search or combine steps over ones that list everything: search contacts rather than list all contacts, or one tool that finds a time and books it. [Choosing the right tools]
- Give each tool one clear, distinct purpose. Overlapping tools distract agents. [Choosing the right tools]
- Describe a tool as you would to a new teammate. Spell out special query formats, niche terms and how resources relate. [Prompt-engineering your tool descriptions]
- Name parameters without ambiguity, such as `user_id` instead of `user`. [Prompt-engineering your tool descriptions]
- Group related tools under a common prefix by service or resource. Test prefix against suffix, because the effect varies by model. [Namespacing your tools]
- Return names and meaningful fields rather than raw technical identifiers. Turning arbitrary IDs into readable names improved Claude's retrieval precision. [Returning meaningful context]
- If later calls need IDs, offer a concise and a detailed response mode. In the Slack example the concise one used about a third of the tokens. [Returning meaningful context]
- Ask for filtering, paging or truncation with sensible defaults on anything that can return a lot. [Optimizing tool responses]
- Make error messages say what to fix and show a correct input. Avoid bare codes and tracebacks. [Optimizing tool responses]
- When output is cut off, have the message suggest a narrower search. [Optimizing tool responses]
- When Claude writes the tool, give it the docs for the libraries and APIs involved. [Building a prototype]
- Write test prompts like real requests, with a goal and several steps, sometimes dozens of tool calls. The post's weaker examples come close to spelling out a single call. [Generating evaluation tasks]
- Pair each test prompt with an outcome that can be checked, and accept valid differences in format or wording. [Generating evaluation tasks]
- Do not require a set path of tool calls. Several may be valid. [Generating evaluation tasks]
- Paste the test transcripts into Claude Code and ask it to find problems and improve the tools together, so descriptions stay consistent. [Collaborating with agents]
- Keep some test tasks aside to check that changes help beyond the ones you tuned on. [Collaborating with agents]

## Watch out
- Agents do not always say what confused them. Read the raw calls and look at what the feedback leaves out. [Analyzing results]
- No single response format, such as XML, JSON or Markdown, is best everywhere. Choose by testing. [Returning meaningful context]
- The Claude Code limit of 25,000 tokens per tool response was the default when this was written. [Optimizing tool responses]
