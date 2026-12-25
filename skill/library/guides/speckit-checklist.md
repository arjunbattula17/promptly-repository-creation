---
title: "Spec Kit: the checklist command template"
url: https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md
fetch_url: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/checklist.md
publisher: "GitHub (Spec Kit)"
published: "not shown"
read: 2026-12-25
scope: general
license: "MIT"
group: "Finding the gaps"
when: "Checking a finished draft for gaps, vague words and conflicts before it is run"
---
# Spec Kit: the checklist command template

**Use when:** Checking a finished draft for gaps, vague words and conflicts before it is run.

## Rules
- Test the writing, not the product. Ask "Is X clearly specified?" and leave "Does it do X?" for later. [Checklist Purpose; Anti-Examples]
- Check five qualities: completeness, clarity, consistency, measurability and coverage. [Execution Steps, 6]
- For each vague term, ask whether it has a number, size or rule attached. "Prominent" and "fast" are the template's examples. [Execution Steps, 6]
- Ask whether the normal, alternate, error, recovery and quality-target cases are each covered. If one is missing, ask whether that was on purpose. [Scenario Classification & Coverage]
- If the task changes stored data, check that the draft says what happens when it fails partway. [Scenario Classification & Coverage]
- Check for empty states, partial failures and several users acting at once. [Examples by quality dimension]
- Point each finding at the line it is about, or mark it as a gap, ambiguity, conflict or assumption. [Traceability Requirements]
- Before asking the person anything, work out the likely audience, depth and risk from the words they used. Skip whatever is already clear. [Execution Steps, 3]
- Merge near-duplicate checks. If the list still passes about 40, choose by risk and impact. [Content Consolidation]
- Never ask the person to restate what they already said. [Execution Steps, 3]

## Watch out
- The template bans words like "verify" and "test" because it only reviews requirements. A prompt for an agent still needs real checks of the finished work.
- The limits of 40 items and 80% of items with a reference are this tool's settings.
