---
title: "A field guide to Claude Fable 5: Finding your unknowns"
url: https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns
fetch_url: https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns
publisher: "Anthropic"
published: "2026-07-06"
read: 2026-12-25
scope: model-specific
models: "Claude Fable 5"
license: "All rights reserved / not stated"
group: "Finding the gaps"
when: "Plan the interview when the user is new to the area, cannot describe what good looks like, or has not noticed what is missing"
---
# A field guide to Claude Fable 5: Finding your unknowns

**Use when:** drafts where the user is new to the area, cannot describe what good looks like, or has not noticed what is missing. Also the best source here on interviewing.

## Rules
- Sort what is known: what the draft says, what the user knows is undecided, what is so obvious to them that they left it out, and what they have not considered. Each has its own remedy: an interview for ambiguities, prototypes for what they only recognize on sight, a blind spot pass for what they have not considered. [Knowing your unknowns; Pre-implementation]
- Put the user's starting point in the prompt: their experience with the problem and codebase, and how far their thinking has got. [Help Claude help you]
- Balance detail. Too specific, and Claude follows the instruction even when it should change course. Too vague, and it falls back on industry defaults. [Help Claude help you]
- When interviewing, ask first the questions whose answers would change the architecture. The author asks for one question at a time. [Interviews]
- For unfamiliar work, ask for a "blind spot pass" that explains the unknown unknowns before any building. [Blind Spot Pass]
- When the user will know it when they see it, ask for several very different directions or a throwaway mock with fake data before the real build. [Brainstorms and prototypes]
- When words fail, point to a reference and say what to copy from it. Source code is the best reference, even in another language, and beats a screenshot. [References]
- Ask for a plan that leads with the decisions most likely to change (data model, interfaces, anything users see) and puts mechanical work last. [Implementation Plans]
- Start the build in a fresh session with the spec and prototype attached. [Implementation notes]
- For long builds, say what to do on a surprise: take the conservative option, log the deviation in a notes file, and keep going. [Implementation notes]
- For work others must approve, ask for one document that combines the prototype, spec and notes. [Pitches and explainers]
- If a long task comes back wrong, spend more time on the unknowns or the plan before retrying. [Matching the Map and Territory]

## Watch out
- Written about Claude Fable 5 by one Anthropic engineer from his own practice. No measurements, and not tested on Opus 5.6 here.
- One question at a time is his preference. Two Anthropic pages on Cowork have Claude ask everything it needs before it starts (claude-blog-fable-5-cowork and an article on getting started with Cowork).
