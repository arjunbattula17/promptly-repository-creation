---
title: "GPT-5 prompting guide"
url: https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/gpt-5/gpt-5_prompting_guide.ipynb
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/gpt-5/gpt-5_prompting_guide.ipynb
publisher: "OpenAI"
published: "2025-08-07 (registry.yaml in the repo)"
read: 2026-12-25
scope: model-specific
models: "GPT-5"
license: "MIT"
group: "Target model"
when: "Tuning how independent a coding or tool-using agent should be, and finding contradictions in a long prompt"
---
# GPT-5 prompting guide

**Use when:** Tuning how independent a coding or tool-using agent should be, and finding contradictions in a long prompt.

## Rules
- To limit exploration, say how to search, when there is enough context, and when to act: for example, stop once the exact content to change can be named. [Prompting for less eagerness]
- When you cap searching, give an escape hatch that allows proceeding under some uncertainty. [Prompting for less eagerness]
- For more independence, tell the agent to continue until solved, choose a reasonable assumption, and document it for the user afterwards. [Prompting for more eagerness]
- State the stop conditions, safe and unsafe actions, and when handing back is acceptable. Payment and delete tools should need confirmation far sooner than search. [Prompting for more eagerness]
- Hunt for contradictions, including exceptions stated only in one place. GPT-5 spends reasoning trying to reconcile them. Fix the priority or spell out the exception. [Instruction following]
- Soften old "be THOROUGH" and "FULL picture" wording. Cursor found it made GPT-5 overuse search on small tasks. [Cursor's prompt tuning]
- Set length separately by output type, such as brief status text but readable, clearly named code. [Cursor's prompt tuning; Verbosity]
- Explain the product around the agent. Telling it that edits appear as proposals the user can reject made it act instead of asking. [Cursor's prompt tuning]
- For changes in an existing app, summarise its principles, directory layout and design rules. [Matching codebase design standards]
- For a new app built in one go, have the model privately write a 5 to 7 category quality rubric and iterate against it. [Zero-to-one app generation]
- Give separable tasks separate turns; the guide reports peak performance that way. [Reasoning effort]
- Tagged sections with clear names improved instruction adherence in Cursor's testing and let one section refer to another. [Cursor's prompt tuning]
- To repair a prompt, give the model the prompt, desired behaviour and actual behaviour, and ask for minimal edits that keep the rest. [Metaprompting]

## Watch out
- OpenAI archived this page: it was removed from the active cookbook in December 2026 and survives only in the repository snapshot linked above. Treat it as advice for older models.
- Reasoning effort, verbosity and the Responses API are settings for API callers, not prompt text. The reported Tau-Bench Retail rise from 73.9% to 78.2% came from an API change, not from wording.
- The advice to add plans and explanations for minimal reasoning applies to that setting only. [Minimal reasoning]
- Telling the agent never to stop at uncertainty and asking it to confirm risky actions pull in opposite directions. The guide ties the choice to the cost of a wrong action.
