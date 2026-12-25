---
title: "Summarization with Claude"
url: https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/summarization/guide.ipynb
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/capabilities/summarization/guide.ipynb
publisher: "Anthropic"
published: "2024-08-07 (cookbook registry date)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Documents, images and data"
when: "Summarise long, legal or technical documents, one or many"
---
# Summarization with Claude

**Use when:** summarising long, legal or technical documents, one or many.

## Rules
- Name the aspects to cover. A bare request to summarise gives a different shape each time and makes gaps hard to spot. [Basic Summarization; Guided Summarization]
- Fit the list to the document type. For a sublease: parties, property, term and rent, duties, consent, special provisions. [Domain-Specific Guided Summarization]
- Say what to write when something is missing, such as "Not specified". [Domain-Specific Guided Summarization]
- Set how technical and how detailed the summary should be for its reader. [Guided Summarization]
- Include at least 2 examples of finished summaries if you need a fixed shape; Claude follows their format without being told to. [Multi-Shot; Best Practices]
- Ask for no opening remarks if only the summary is wanted. [Multi-Shot; Best Practices]
- For many related documents, or one very long one, summarise each part with the same headings, then ask for one merged summary under those headings. [Meta-Summarization]
- Decide up front what a good summary means for this use, since readers value different things. [Introduction; Evaluations]

## Watch out
- The recorded comparison is old: Claude 3.5 Sonnet against Claude 3 Haiku on nine documents, best pass rate 66%.
- In the sample run, merging three separate leases blurred their parties, sizes and dates into one. Our advice: ask the merged summary to say which document each fact comes from.
- Splitting documents into small chunks was a workaround for long input. Check whether the text simply fits first.
