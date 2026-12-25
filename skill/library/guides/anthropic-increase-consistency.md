---
title: "Increase output consistency"
url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency
fetch_url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Prompts that other people or systems reuse"
when: "Writing prompts that run many times and must give the same shape, facts or character each time"
---
# Increase output consistency

**Use when:** Writing prompts that run many times and must give the same shape, facts or character each time.

## Rules
- Define the output exactly: name every field, its type and its allowed values, in JSON, XML or a custom template. [Specify the output format you want]
- Show an example of the finished output. The page says this works better than abstract instructions. [Constrain with examples]
- Put the length of each part inside the template, such as a short overview and a shorter strategy line. [Constrain with examples]
- Ground repeated answers in one fixed set of information, tell Claude to check it first, and have it name the entry it used. [Use retrieval for contextual consistency]
- Split a complex job into smaller prompts that each do one thing. [Chain prompts for complex tasks]
- For a persona, describe personality, background and quirks in detail in the system prompt. [Keep Claude in character]
- List common situations and the expected response to each, including what to say when a request is unclear or not allowed. [Keep Claude in character]

## Watch out
- The page still shows prefilling. It is not supported on Claude 4.6 and later models or Claude Mythos Preview; use structured outputs or instructions.
- For JSON that must match a schema, API callers should use structured outputs instead of prompt wording, unless they need more flexibility than a schema allows.
