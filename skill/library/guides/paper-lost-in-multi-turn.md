---
title: "LLMs Get Lost In Multi-Turn Conversation"
url: https://arxiv.org/abs/2505.06120
fetch_url: https://arxiv.org/html/2505.06120
publisher: "Laban, Hayashi, Zhou and Neville (Microsoft Research, Salesforce Research)"
published: "2025-05-09"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "General writing of prompts"
when: "Turn a long back-and-forth into one complete prompt, or restart a chat that has gone wrong"
---
# LLMs Get Lost In Multi-Turn Conversation

**Use when:** drafts that come out of a long chat, that will be fed to the model a piece at a time, or that try to rescue a conversation that has gone wrong.

## Rules
- Put every requirement you know into one message. The same facts given as a single bulleted list scored 95.1% of the original full prompt. Given one per turn, scores fell 39% on average. [6.1]
- Do not count on splitting the information into fewer turns. With GPT-4o and GPT-4o-mini, results became unreliable as soon as it was spread over two turns. [6.3]
- When a chat goes wrong, collect everything said so far into one message and start a new conversation with it, rather than correcting the old one. [7.4]
- If the exchange must run over several turns, repeat all earlier requirements each time. With GPT-4o and GPT-4o-mini this recovered 15-20% of the loss, so it is second best. A full recap at the end did better, but still fell short of one complete prompt. [7.1]
- Have the model ask or discuss before it drafts. When the first full answer came in the first 20% of turns, the average score was 30.9. When it came in the last 20%, it was 64.4 (code and math tasks). The advice to say so in the prompt is an inference from this result. [F.1]
- Ask for short replies while requirements are still being settled. On five of six tasks, the shortest replies scored 10-50% higher than the longest. Asking for this is an inference. [F.4]
- State again anything important that was said in the middle of a chat. In a task that added documents turn by turn, summaries cited those from the first and last turns most. Restating is an inference. [F.3]
- Splitting is safe when each piece can be finished by itself, such as translating a document a few sentences at a time. [7.3]

## Watch out
- Tested 15 models from 2024 and early 2025, including GPT-4.1, o3, Gemini 2.5 Pro and Claude 3.7 Sonnet. All are older than the models in use now.
- The users were simulated and revealed at most one fact per turn. The tasks had checkable answers in English. Creative work was not tested.
- The loss was mostly in reliability: best-case ability fell 16%, while the gap between good and bad runs grew 112%. One good run proves little.
- Two reasoning models (o3 and DeepSeek-R1) did no better than the rest. A lower temperature barely helped.
