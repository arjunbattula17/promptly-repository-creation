---
title: "What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts"
url: https://arxiv.org/abs/2505.13360
fetch_url: https://arxiv.org/html/2505.13360
publisher: "Chenyang Yang, Yike Shi, Qianou Ma, Michael Xieyang Liu, Christian Kästner, Tongshuang Wu (Carnegie Mellon University)"
published: "19 May 2025, revised 24 Apr 2026"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Finding the gaps"
when: "Decide which missing requirements to ask about and state, and which to leave to the model's defaults"
---
# What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts

**Use when:** Decide which missing requirements to ask about and state, and which to leave to the model's defaults.

## Rules
- Look first for conditional requirements: what should happen only for some inputs. Models filled these in unaided in 22.9% of cases, against 53.2% for requirements that always apply. [3.2, Appendix C.1]
- Ask about style next (filled in 32.0% of cases), then content (39.9%). Spend the fewest questions on format, which models got right unaided in 70.7% of cases. [Appendix C.1]
- Look for gaps in three ways: read existing prompts for the same job, list how the result could fail, and study faulty outputs. The last found the requirements that models miss most. [3.1, Appendix C.1]
- Think past the examples in the draft. A requirement that matters for 20% of inputs and is broken half the time needs more than 29 examples before it shows up with 95% probability. [Appendix B]
- Write each requirement so that it covers one thing and could be checked with a yes or no. [Appendix A.4, the authors' own elicitation prompts]
- Do not state everything. Requirements that were each followed 98.7% of the time alone fell to 85.0% on average for GPT-4o when 19 were given together. Leave out what the model does anyway. [3.4]
- Check pairs that pull against each other, such as plain enough for a beginner and also covering error handling. About 11.4% of pairs conflicted, with drops of up to 41.1%. [Appendix C.3]
- Merge related requirements and put them in a logical order. The better optimised prompts did this. [4.2]
- State a requirement that must hold across model versions, even if today's model already meets it. Unstated ones were almost twice as likely to get worse by over 20% after a model update. (Inference from the result.) [3.3]

## Watch out
- Main tests used GPT-4o, o3-mini and Llama 3 models from 2024 and early 2025, all older than the models in use now. The authors say the results held on Gemini 2.5 Flash too. Which requirements a newer model fills in will differ.
- Leaving a requirement out cost 22.6 points of accuracy on average and up to 93.1, but 41.1% of unstated requirements were met at least 98% of the time. [3.2]
- Three main tasks (explaining code, travel advice, product text), 60 requirements and synthetic prompts, scored mostly by a model. The authors aim at prompts reused in applications; a one-off request carries less risk. [1, Limitations]
