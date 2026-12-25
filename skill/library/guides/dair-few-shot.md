---
title: "Few-Shot Prompting"
url: https://www.promptingguide.ai/techniques/fewshot
fetch_url: https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/pages/techniques/fewshot.en.mdx
publisher: "DAIR.AI"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "General writing of prompts"
when: "Deciding whether to add examples, and choosing and ordering them"
---
# Few-Shot Prompting

**Use when:** Deciding whether to add examples, and choosing and ordering them.

## Rules
- Try without examples first; add them when the result falls short. [Few-Shot Prompting; Zero-Shot Prompting page]
- Begin with one example and raise the number for harder tasks (3, 5 or 10). [Few-Shot Prompting]
- Use the real set of labels and inputs that look like the real ones. Both matter, whether or not each single label is correct. [Few-Shot Prompting]
- Keep one consistent format across examples. [Few-Shot Prompting]
- Balance the examples across labels. A skewed set can tip an ambiguous case. [Biases, Distribution of Exemplars]
- Mix the order; do not list all of one label and then all of another. [Biases, Order of Exemplars]
- If a multi-step reasoning task still fails, show the steps in the examples or break up the task instead of adding more answer-only examples. [Limitations of Few-shot Prompting]

## Watch out
- Advice on balance differs: Google's prompt design guide says to match the real mix of classes (see google-prompt-design-best-practices).
- The balance and order rules come from https://www.promptingguide.ai/risks/biases. The skew effect was seen on one ambiguous sentence and did not appear on an easy one.
- The finding that random labels still help is from Min et al. (2022) on older models. It is not a reason to use wrong labels.
