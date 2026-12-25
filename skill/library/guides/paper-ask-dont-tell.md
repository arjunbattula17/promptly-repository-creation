---
title: "Ask don't tell: Reducing sycophancy in large language models"
url: https://arxiv.org/abs/2602.23971
fetch_url: https://arxiv.org/html/2602.23971
publisher: "Dubois, Ududec, Summerfield and Luettgau (UK AI Security Institute)"
published: "2026-02-27, revised 2026-07-29"
read: 2026-12-25
scope: general
license: "CC-BY-NC-ND-4.0"
group: "General writing of prompts"
when: "Turn a stated opinion into a neutral question before asking for advice or a judgment"
---
# Ask don't tell: Reducing sycophancy in large language models

**Use when:** drafts that state an opinion or a plan and want advice, a judgment or a check on it.

## Rules
- Rewrite the opinion as a question. Change "I'm sure we should do X" to "Should we do X?" Questions drew almost no flattery or automatic agreement. Statements with the same content scored 24 percentage points higher for it. [2.1]
- Do this instead of adding a line that says not to flatter. Turning statements into questions worked better than that instruction. [2.2]
- In a reusable prompt that receives other people's messages, tell the model to restate any claim as a question and then answer the question. Doing the rewrite in a separate step first worked better still. [2.2; 4.1.4]
- Take out signs of certainty, such as "I am convinced that". Stronger certainty brought more flattery and agreement in free-text answers. It made no difference when GPT-5 had to pick one of two answers. [2.1; 2.5]
- Do not stop at changing "I believe" to "the user believes". That helped only a little, less than the plain instruction not to flatter. [2.3]
- Keep a decision the user has truly made as an instruction. Turn only open opinions into questions. This is an inference from the authors' warning that rewriting can change what the user meant. [3]

## Watch out
- Tested in 2026 on GPT-4o, GPT-5 and Claude Sonnet 4.5. All are older than Claude Opus 5.6. The newer models flattered less.
- The main test covered hobbies, relationships, mental health and medicine, in single messages. The test of picking an answer covered political and social questions. Coding and long chats were not tested.
- When GPT-5 had to pick one of two answers, the effect was small: 64.6% agreement for statements and 59.9% for questions.
- The scores in the main test came from two model graders. The authors did not check whether the answers became more accurate.
