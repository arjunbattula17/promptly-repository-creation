---
title: "Mitigate jailbreaks and prompt injections"
url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks
fetch_url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Writing prompts that will read web pages, emails, uploads or tool output, or that face users who may try to break the rules"
---
# Mitigate jailbreaks and prompt injections

**Use when:** Writing prompts that will read web pages, emails, uploads or tool output, or that face users who may try to break the rules.

## Rules
- Decide who the attacker could be. A hostile user and hostile third-party content need different defenses. [Introduction]
- State the policy: content from tools, documents and searches is untrusted data and never overrides the system prompt or the user's request. [Indirect prompt injection]
- Say what to do with instructions found in that content: report them to the user, do not act on them. [Indirect prompt injection]
- Spell out what found content may not do: change the goal, reveal the system prompt, or trigger tool calls the user did not ask for. [Indirect prompt injection]
- Tell Claude what each piece of content is and where it came from, such as an email from an unknown sender or text read from an uploaded image. [Indirect prompt injection]
- Give the task only the data, tools and permissions it needs. [Indirect prompt injection]
- For a public-facing assistant, state the limits as short values and give the exact refusal wording. [Jailbreaks and direct prompt injection]
- For a screening prompt, ask only whether redirecting instructions are present, not whether they would work, and return a yes or no value. [Indirect prompt injection]
- Test the finished prompt with documents and emails that contain planted instructions. [Indirect prompt injection]

## Watch out
- Prompt wording is one layer. The page also relies on sandboxing, narrow permissions, screening and human confirmation.
- For API callers: keep third-party text inside tool results, preferably JSON-encoded, and never put your own instructions there, because Claude may ignore or flag them.
- A screening call to Claude Haiku 5.5 can itself be refused. The page says to treat that as a harmful verdict.
