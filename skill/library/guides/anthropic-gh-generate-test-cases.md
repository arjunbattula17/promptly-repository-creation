---
title: "Generate Synthetic Test Data for Your Prompt Template"
url: https://github.com/anthropics/claude-cookbooks/blob/main/misc/generate_test_cases.ipynb
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/misc/generate_test_cases.ipynb
publisher: "Anthropic"
published: "2024-08-16 (cookbook registry date)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Defining and checking \"done\""
when: "Create sample inputs or few-shot examples for a prompt template when real ones are missing or private"
---
# Generate Synthetic Test Data for Your Prompt Template

**Use when:** needing sample inputs or few-shot examples for a prompt template when real ones are missing or private.

## Rules
- Give Claude the whole prompt template and the list of its inputs, and ask for a full value for each input. [Prompt Template for Generating the Data]
- Have it first summarise what the template is for, then plan each input: who supplies it in real use, and its length, format and tone. [Prompt Template]
- Give any real examples you have, and ask for new ones from the same kind of source that still differ enough to add something. [Prompt Template]
- Correct the plan rather than each output. Say what you know about the real thing (numbered items, longer documents, less formal questions) and regenerate. [Editing the planning]
- Feed earlier generated cases back in so the next ones differ. [Editing the planning]
- To turn cases into few-shot examples, pair each with an ideal answer that you wrote, or that Claude drafted and you edited. [Closing section]

## Watch out
- No accuracy figures are given. Invented cases are the least faithful source of test data (see anthropic-gh-eval-design).
- Aimed at templates filled in by code, not one-off requests.
