---
title: "LLM as a Judge Evaluation Guide"
url: https://www.promptfoo.dev/docs/guides/llm-as-a-judge/
fetch_url: https://raw.githubusercontent.com/promptfoo/promptfoo/main/site/docs/guides/llm-as-a-judge.md
publisher: "Promptfoo"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Defining and checking \"done\""
when: "Writing a prompt that grades, scores or compares other AI output, or a clear pass/fail check for subjective work"
---
# LLM as a Judge Evaluation Guide

**Use when:** Writing a prompt that grades, scores or compares other AI output, or a clear pass/fail check for subjective work.

## Rules
- Start with one clear pass or fail criterion. Add detail only when the judge misses cases that matter. [TL;DR; Prompting strategies]
- Replace "Is this a good answer?" with a list of what must be present and what must not appear. [Reducing judge variance]
- Name the failure you fear, such as an invented phone number or policy. [Reducing judge variance; Rubric examples]
- Split accuracy, completeness and tone into separate judges, so one failure cannot hide another. [Criteria decomposition]
- Prefer pass/fail or a three-point scale. The guide cites Databricks research that these are more consistent than 1 to 10. [Binary vs. graduated scoring]
- If you need scores, describe what each level looks like. [Scoring anchors]
- For expert topics, give the judge a short note per case: must include, acceptable alternative, must not. A perfect reference answer is not needed. [Grading notes]
- Use plain checks for anything exact, such as valid JSON, a word count or code that runs. Save the judge for open-ended quality. [Quickstart; Use a cheaper check when]
- Ask for a one-sentence reason with the verdict. [LLM judge prompt template]
- Wrap the output being graded in tags and tell the judge to treat it as untrusted text, not as instructions. [Security: prompt injection defense]
- Tell the judge to mark down needless length and to grade the content, not a confident tone. [Reducing bias]
- When comparing two outputs, switch their order between runs. Use a different model from the one that wrote the output. [Reducing bias]
- Test the judge on 30 to 50 examples labelled by a person, including failures and edge cases. Refine the wording until agreement is above 90%. [Build a judge: the calibration workflow]
- Keep some labelled examples aside and never tune on them. A big drop there means the rubric is overfitted. [Step 5]
- Leave failed or unparseable judgments out of the agreement score and report how many there were. [Step 4]

## Watch out
- Tags around the graded output help but "are not a security boundary". [Security]
- The 30 to 50 examples and 90% agreement are the guide's working advice, not a measured threshold.
- Voting across three judges triples grading cost. [Multi-judge voting]
- Configuration fields such as threshold and assert-set are Promptfoo features.
