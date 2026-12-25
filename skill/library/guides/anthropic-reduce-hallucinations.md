---
title: "Reduce hallucinations"
url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
fetch_url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Research, analysis and writing"
when: "Writing prompts that make factual claims, summarize sources, or feed a decision where a wrong fact is costly"
---
# Reduce hallucinations

**Use when:** Writing prompts that make factual claims, summarize sources, or feed a decision where a wrong fact is costly.

## Rules
- Give explicit permission to say it does not know, and give the wording to use when the source lacks the answer. [Basic hallucination minimization strategies]
- For documents over 20k tokens, ask for word-for-word quotes first, then have the analysis refer to those quotes by number. [Basic hallucination minimization strategies]
- Say what to output if no relevant quote exists. [Basic hallucination minimization strategies]
- Require a source or quote for each claim, so a reader can check it. [Basic hallucination minimization strategies]
- Add a pass after drafting: find a supporting quote for each claim, remove any claim that has none, and mark where it was removed. [Basic hallucination minimization strategies]
- If only the supplied material may be used, say so, and rule out general knowledge. [Advanced techniques]
- For important results, run the same prompt more than once and compare. Differences can point to invented facts. [Advanced techniques]
- Use a follow-up prompt to verify or expand on earlier statements. [Advanced techniques]

## Watch out
- These steps reduce false claims but do not remove them. The page says to validate critical information yourself.
- To inspect reasoning, the page uses summarized thinking, an API display setting. Do not ask for the reasoning in the answer.
