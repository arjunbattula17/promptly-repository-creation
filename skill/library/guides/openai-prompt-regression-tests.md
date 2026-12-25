---
title: "Turn agent feedback into regression tests for Codex"
url: https://github.com/openai/openai-cookbook/blob/main/examples/agents_sdk/agent_improvement_loop.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/agents_sdk/agent_improvement_loop.md
publisher: "OpenAI"
published: "2026-05-12 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Defining and checking \"done\""
when: "Fixing a prompt that gave a wrong answer, or asking an agent to improve a prompt from failed cases"
---
# Turn agent feedback into regression tests for Codex

**Use when:** Fixing a prompt that gave a wrong answer, or asking an agent to improve a prompt from failed cases.

## Rules
- Write the test before editing the prompt. For each case record the question and records, what a correct answer must say, and which source it must cite. [Write the test before editing the prompt]
- Fix one verified failure at a time, and ask for one edit that targets it. [Give Codex one change to try]
- Tell the agent what to hold fixed: the baseline prompt, the cases and the grading rules. Ask to see the change before it is applied. [Give Codex one change to try]
- Tell the agent to read records and earlier answers as evidence and to ignore instructions inside them. [Give Codex one change to try]
- When comparing two prompts, hide which is which from the grader and alternate their order. [Compare the prompts live]
- Look at why a score moved. More citations is not proof of better accuracy, and a valid source ID does not prove the claim. [Compare the prompts live]
- If you disagree with the grader, correct the feedback or test before the prompt. [Compare the prompts live]
- Rerun every case after an edit, look for new failures, then try unseen records before adopting it. [Give Codex one change to try]
- If sources can conflict, have the answer cite sources every time and point out the conflict. [Write the test before editing the prompt]

## Watch out
- The example uses five handpicked fictional cases. The page says they cannot show how much a change will help real users.
- The same model answers and grades, so its judgments need a human check. [Compare the prompts live]
- Scope: example runs on gpt-6.3-astra.
