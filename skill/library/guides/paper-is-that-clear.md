---
title: "Is That Clear? The Impacts of Clarifying Questions on Human-LLM Interaction"
url: https://arxiv.org/abs/2611.01087
fetch_url: https://arxiv.org/html/2611.01087
publisher: "Zheng, Zheng, Zhu and Ma (University of Queensland, Tongji University, Renmin University of China, Chinese Academy of Sciences)"
published: "2026-10-31"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Finding the gaps"
when: "Interview a user without leaving them too confident in the result, and flag what they still need to check"
---
# Is That Clear? The Impacts of Clarifying Questions on Human-LLM Interaction

**Use when:** any draft where you ask the user questions first, above all when the result has firm requirements they must check.

## Rules
- After an interview, have the result checked against every firm requirement, starting with the topics you asked about. People who had answered questions accepted 60% of faulty answers when the fault was in a topic they had been asked about, and 43% when it was elsewhere. [4.2.1; 5.3]
- Keep a preference and its hard limit as two separate requirements. An answer can follow the user's choice and still break the limit, such as a lock they can fit themselves that arrives after the deadline. [3.3.4; 5.2.1]
- In the finished prompt, ask for a short closing note: which requirements were checked, which parts rest on assumptions, and what is still open. The authors suggest cues like these for product design. Putting them in a prompt is an inference. [5.3]
- Do not mark a whole topic as settled because the user answered one question on it. [5.3]
- Direct the user's own check at one specific thing, such as comparing the schedule with their deadline. A plain request to confirm only invites a yes. [5.3]
- Offer choices that each state a benefit and a drawback. The study used two such options per question and two questions per task. People found them relevant and little effort. [3.3.3; 4.5.3]

## Watch out
- The advice cited to section 5.3 is what the authors suggest from their results. They did not test it.
- An experiment in 2026 with 180 people. The answers were written in advance with model help, so this measures how people behave and not how well a model performs.
- People who answered questions reviewed the result for 55.0 seconds on average, against 80.7. They accepted 52% of faulty answers unchanged, against 39%.
- Reports of noticing the fault did not differ significantly between the groups with and without questions.
- The tasks were everyday choices such as travel and shopping, with no real consequences. Coding was not tested.
- This is no reason to stop asking. Questions raised satisfaction and led to fewer change requests about preferences.
