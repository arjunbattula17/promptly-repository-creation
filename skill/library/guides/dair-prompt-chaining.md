---
title: "Prompt Chaining"
url: https://www.promptingguide.ai/techniques/prompt_chaining
fetch_url: https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/pages/techniques/prompt_chaining.en.mdx
publisher: "DAIR.AI"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "General writing of prompts"
when: "A draft that packs several operations into one request, especially questions about a long document"
---
# Prompt Chaining

**Use when:** A draft that packs several operations into one request, especially questions about a long document.

## Rules
- Split the job when one very detailed prompt struggles. Each step's output becomes the next step's input. [Introduction to Prompt Chaining]
- For questions on a long document, first extract the relevant quotes, then answer from the quotes plus the document. [Prompt Chaining for Document QA]
- Give the extraction step a fixed reply for when nothing relevant is found. [Prompt Chaining for Document QA]
- Wrap each step's output in named tags so the next step can refer to it. [Prompt Chaining for Document QA]
- Give clean-up, such as removing citation marks, its own small step. [Prompt Chaining for Document QA]
- Use the split to find faults: inspect and fix the stage that failed. [Introduction to Prompt Chaining]

## Watch out
- The example used gpt-4-1106-preview. The page has no comparison of one prompt against a chain.
