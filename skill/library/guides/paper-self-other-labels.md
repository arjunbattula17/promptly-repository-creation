---
title: "Self- and Other-Labels Induce Bidirectional Bias in LLM Judges"
url: https://arxiv.org/abs/2608.18091
fetch_url: https://arxiv.org/html/2608.18091
publisher: "Chae, Kim, Jung, Choi and Jung (KAIST)"
published: "2026-06-06, revised 2026-10-16"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Defining and checking \"done\""
when: "Ask for a review of work without telling the reviewer who made it"
---
# Self- and Other-Labels Induce Bidirectional Bias in LLM Judges

**Use when:** prompts that ask for a review, a score or a critique, above all when Claude or another model made the work.

## Rules
- Leave out who made the work. Do not write "your own" or say that another model wrote it. The same item scored 0.43 points higher on a 7-point scale when labelled as the judge's own than when labelled as another model's. [4.2.2; 5.2]
- Do not use a false label to make the judge strict or kind. Labels shifted scores whether true or false, and for some judges in only one direction. [4.2; 4.2.3]
- In a loop where a model improves its own draft, hand the draft to the reviewer in a fresh context as an unlabelled document. The authors warn that such loops mark work as the judge's own. The fix is an inference, and they say it still needs testing. [5.2]
- First check that the judge uses the whole scale. Two of ten judges put at least 81% of their ratings on two neighbouring scores, and those two produced most of the apparent favouritism. [4.1.1; 4.1.3]
- Score separate qualities, each with a described scale. On research proposals, a label saying the work was the judge's own raised scores for novelty and lowered them for feasibility, so a single total can hide the shift. This is an inference from the results. [3.2.1; 5.2]

## Watch out
- Tested in 2026 on ten models, including Claude Opus 4.7, GPT-5.5 and Gemini 3.1 Pro. Claude Opus 4.7 scored work labelled as its own 0.275 points higher than unlabelled work, and work labelled as another model's about the same.
- With no labels, judges did not favour their own work once quality and strictness were accounted for. Another 2026 paper did find such a bias on code tests.
- The main task was choosing story ingredients. A second test on research proposals found a smaller shift of 0.196 points on a 10-point scale.
- Work with a checkable right answer was not tested, and the scoring guide was not compared with human judgment.
