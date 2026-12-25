---
title: "Best practices for prompt engineering for 2026"
url: https://claude.com/resources/articles/best-practices-for-prompt-engineering
fetch_url: https://claude.com/resources/articles/best-practices-for-prompt-engineering
publisher: "Anthropic"
published: "2025-11-10"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "General writing of prompts"
when: "Improve almost any general draft, above all one that is vague, has no stated purpose or format, or is loaded with old prompting tricks"
---
# Best practices for prompt engineering for 2026

**Use when:** improving almost any general draft, above all one that is vague, has no stated purpose or format, or is overloaded with old prompting tricks.

## Rules
- Open with the action verb and the request itself. Cut preamble. [Be explicit and clear]
- Say what the output must contain and how deep it should go, not only the topic. If you want a full-featured result, ask for that in words. [Be explicit and clear]
- Give the reason behind a constraint, plus the audience, the use of the output and the problem being solved. A reason lets Claude settle related choices you did not mention. [Provide context and motivation]
- Check four things for specificity: limits (length, format, timeline), context (who and why), output structure, and hard requirements such as budget or technical limits. [Be specific]
- Add an example only when the format or tone is easier to show than describe, or when plain instructions gave uneven results. Start with one and add more only if the output still misses. [Use examples]
- Check every detail of an example. The page says Claude 4.x and similar models copy those details closely, unwanted ones included. [Use examples]
- For data, research and extraction, say what to do when the evidence is missing: state that it is insufficient, or return null, rather than guess. [Give permission to express uncertainty; Putting it all together]
- State format as what to do, for example flowing paragraphs, rather than what to avoid. [Control the output format]
- Match the prompt's own formatting to the output you want. Less markdown in the prompt tends to give less markdown back. [Control the output format]
- If you want a change made, say "change this function", not "can you suggest changes". [Troubleshooting]
- Split a job into separate prompts when it has distinct stages, when a check between stages adds value, or when one prompt gives unreliable results. A draft, review, improve chain is the page's example. [Prompt chaining]
- Name the perspective you want (for example risk tolerance and long-term growth) instead of assigning an elaborate expert persona. [Role prompting]
- Use headings and plain references to sections by default. Keep XML tags for very complex prompts with mixed content, or where the edge of a block must be unmistakable. [XML tags for structure]
- Put the most critical details at the start or end of a long input. [Working with long content]
- Use the fewest techniques that work, and test each addition. The best prompt reaches the goal reliably "with the minimum necessary structure". [Common mistakes; Final words]
- Move instructions that apply to every session into CLAUDE.md or a skill rather than repeating them in each prompt. [Final words]

## Watch out
- Dated November 2025, but it mentions Claude 5, so parts were edited later. It mixes advice for Claude 4.x with a note that Claude 5 generation models need "less scaffolding, more curation".
- Its "think step by step" advice is conditional: it prefers built-in thinking where that exists, but says explicit steps can still help on complex tasks. The later Opus 5.5 page says to delete "think hard" and "think carefully".
- The prefill section describes API use. In a chat or Claude Code prompt the equivalent is an explicit format instruction.
- No measurements are given for any of these techniques.
