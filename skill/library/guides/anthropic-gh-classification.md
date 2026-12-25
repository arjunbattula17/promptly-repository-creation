---
title: "Classification with Claude: Insurance Support Ticket Classifier"
url: https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/classification/guide.ipynb
fetch_url: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/capabilities/classification/guide.ipynb
publisher: "Anthropic"
published: "2024-05-19 (cookbook registry date)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Documents, images and data"
when: "Sort items into categories: tickets, emails, feedback, documents"
---
# Classification with Claude: Insurance Support Ticket Classifier

**Use when:** sorting items into categories: tickets, emails, feedback, documents.

## Rules
- Define every category with a label and the kinds of requests it covers, not the label alone. [Problem Definition]
- Write definitions that separate look-alikes, such as a question about a bill versus a complaint about a wrong charge. [Category Definitions; Chain-of-Thought]
- Include a category for what fits nowhere else. [Category Definitions]
- Wrap categories, item and examples in separate tags. [Building the Simple Classifier]
- Ask for the label only, in a named tag, if a program will read it. [Building the Simple Classifier]
- Add labelled examples close to the item being sorted. This was the largest gain: about 70% to 94%. [RAG Results Analysis]
- When categories blur, have it weigh all the information and make a case for its choice before answering. That raised 94% to 97%, about two more tickets of 68. [Chain-of-Thought Results Analysis]
- Look at which categories get confused with each other, not only the overall score, and fix those definitions first. [Evaluation Framework]

## Watch out
- Figures come from 68 test tickets, 10 categories, synthetic data; the notebook now runs Claude Haiku 5.5, and a recorded rerun used Claude Haiku 4.5 (95.59% at best). The guide says to test on hundreds or thousands.
- The best examples were chosen per item by similarity search, which needs code. A fixed set of examples in the prompt was not measured.
- The reasoning step that gave 97% uses scratchpad tags, and in the recorded rerun its gain over examples alone ranged from none to about 6 points depending on settings. On current thinking models raise effort instead (see anthropic-gh-prompt-audit).
