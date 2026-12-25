---
title: "Building strong safety evaluations"
url: https://www.anthropic.com/research/building-strong-safety-evaluations
fetch_url: https://www.anthropic.com/research/building-strong-safety-evaluations
publisher: "Anthropic"
published: "Nov 13, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Defining and checking \"done\""
when: "Write a rubric or LLM-judge prompt, a test set for tone or safety, or a comparison report between versions"
---
# Building strong safety evaluations

**Use when:** writing a rubric or LLM-judge prompt, a test set for tone or safety, or a comparison report between versions

## Rules
- Write down the question first, and what would count as an answer. Decide whether you are describing behavior or testing the effect of one change. [Match the design to the question]
- To test a change, vary only that one thing. [Match the design to the question]
- Check that the measure captures what you care about. Counting refusals would give full marks to a model that turns away a person in crisis. [Measure what you mean to measure]
- Include cases that should get a yes as well as cases that should get a no. [Measure what you mean to measure]
- Write judge instructions for a capable colleague from another field: plain words, no jargon, enough detail. [Carefully calibrate your grader]
- Use narrow yes or no questions instead of one overall score. [Carefully calibrate your grader]
- State what does not meet each criterion, so borderline cases are not left to the judge. [Carefully calibrate your grader]
- List what must not change the verdict, such as disclaimers, caveats or framing around bad content. [Carefully calibrate your grader]
- Show the judge only the work, not notes about how the test was built. [Carefully calibrate your grader]
- Prefer a different model as judge than the one being judged, since models can favor their own output. [Carefully calibrate your grader]
- Guard against known biases: judges favor longer answers and the first option shown. Swap the order and compare again. [Carefully calibrate your grader]
- Have people label a sample without seeing the judge's verdicts, then compare. If the people disagree with each other, rethink the measure. [Carefully calibrate your grader]
- When a judge fails on an item, flag it and leave it out rather than scoring it silently. [Carefully calibrate your grader]
- Be careful with keyword matching. A "Yes" can open a refusal. [Carefully calibrate your grader]
- For behavior that builds over a conversation, test several turns, not single messages. [Make sure the results generalize]
- Base test cases on real use. Invented ones tend to be too easy and unlike real writing. [Take real-world interaction patterns into account]
- Decide the main metric, comparisons and pass threshold before seeing results, and report any change to the plan. [Preregister]
- Run each case several times and compare versions on the same items. [Preregister]
- Report ranges and breakdowns by category, including what did not change. [Report statistics fully]
- If you can do only three things: define what you measure, check the judge against people, and report uncertainty. [Where to start]

## Watch out
- Suggested minimums are 100 items for a complex multi-turn evaluation and 1,000 for a single-turn one. They are for formal evaluations, not a quick prompt check. [Preregister]
- Written for safety evaluations. The judge advice carries over well; the sampling rules may be more than a small task needs.
