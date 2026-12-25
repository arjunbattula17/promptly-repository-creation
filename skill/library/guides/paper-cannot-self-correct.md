---
title: "Large Language Models Cannot Self-Correct Reasoning Yet"
url: https://arxiv.org/abs/2310.01798
fetch_url: https://arxiv.org/html/2310.01798
publisher: "Huang, Chen, Mishra, Zheng, Yu, Song and Zhou (Google DeepMind, University of Illinois at Urbana-Champaign)"
published: "2023-10-03, revised 2024-03-14"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Defining and checking \"done\""
when: "Replace a request to double-check with a check that brings in new evidence"
---
# Large Language Models Cannot Self-Correct Reasoning Yet

**Use when:** drafts that end with a line such as "review your answer and fix any mistakes", or that plan several rounds of self-review.

## Rules
- Give the model something outside its own opinion to check against: test results, error messages, a search, a calculator, or your feedback. Reviewing with no new evidence lowered accuracy for every model tested on math and common-sense questions. [3.2; 6]
- Put every requirement in the first prompt and not in a later review step. One clear added instruction to use all the given words scored 81.8, against 67.0 for a vague prompt followed by self-review. [5, Table 8]
- If you have the true result, such as a passing test, use it to decide when to stop. Reviewing helped when correct answers were left alone. [3.2, Table 2]
- To spend more effort on a hard question with one right answer, take several independent answers and keep the most common. With nine responses each, that scored 88.2, against 83.0 for models debating one another. [4, Table 7]
- Do not hope that better wording will save a bare self-check. Three wordings of the review request all failed to raise accuracy. [3.2, Tables 5 and 6]

## Watch out
- Tested in 2023 on GPT-3.5, GPT-4, GPT-4-Turbo and Llama 2, all far older than the models in use now. Our reading, not the paper's: current models that reason before answering may do better, so use this as a reason to add evidence and not as a rate.
- GPT-4 fell from 95.5% to 91.5% on grade-school math after one review, and to 89.0% after two.
- The result covers reasoning. The authors say self-review can still help with style and safety. [7]
- It does not count against checking files, running code or rereading sources, because those bring in evidence.
