---
title: "Legal summarization"
url: https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization
fetch_url: https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Documents, images and data"
when: "Writing prompts that summarize contracts, policies, reports or other long documents"
---
# Legal summarization

**Use when:** Writing prompts that summarize contracts, policies, reports or other long documents.

## Rules
- List the details the summary must cover. No single summary is correct, so Claude needs to know what matters to this reader. [Determine the details you want the summarization to extract]
- Fix the structure: one tagged section per detail, with bullets inside. [Build a strong prompt]
- Say what to write when the document does not state something, such as "Not specified". [Build a strong prompt]
- Set length, level of detail and how technical the wording may be. [Build a strong prompt]
- Name the reader. For non-experts, ask for no legal jargon. [Establish success criteria]
- Ask for citations to the places in the document that support each legal point. [Decide whether to use Claude for legal summarization]
- Give a role that fits the document type. [Build a strong prompt]
- If the material does not fit in one context, summarize parts with the same list of details, then combine the part summaries. [Perform meta-summarization to summarize long documents]
- Judge the result on facts, correct terms, brevity, consistent structure, readability and fairness. [Establish success criteria]

## Watch out
- The page says part-by-part summaries often catch details that a single pass misses, but gives no figures.
- Have a legal professional review summaries that people will rely on.
- The page's own example puts the document after the instructions, while Prompting best practices says to put long documents first.
