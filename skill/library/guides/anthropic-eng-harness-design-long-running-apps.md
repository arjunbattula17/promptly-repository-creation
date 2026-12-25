---
title: "Harness design for long-running application development"
url: https://www.anthropic.com/research/harness-design-long-running-apps
fetch_url: https://www.anthropic.com/research/harness-design-long-running-apps
publisher: "Anthropic"
published: "Mar 24, 2026"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Long, unattended or multi-agent work"
when: "Write criteria for subjective work such as design, set up a separate reviewer, or decide how much structure a long build needs"
---
# Harness design for long-running application development

**Use when:** writing criteria for subjective work such as design, setting up a separate reviewer, or deciding how much structure a long build needs

## Rules
- Turn a taste question into criteria that can be scored. Ask whether the work follows named principles, not whether it is beautiful. [Frontend design]
- For interface design, the author scored four things: overall design quality, originality, craft and functionality. [Frontend design]
- Put more weight on what the model does poorly by default. Claude was already good at craft and function but bland on design and originality. [Frontend design]
- Name the generic patterns to avoid, such as unmodified stock components or purple gradients over white cards. [Frontend design]
- Give the criteria to the maker as well as the reviewer. They improved even the first attempt, before any feedback. [Frontend design]
- Choose the words in criteria with care, because they steer the style. A phrase about museum quality pushed designs toward one look. [Frontend design]
- Calibrate a reviewer with example scores that show the breakdown. [Frontend design]
- Use a separate reviewer. Agents asked to judge their own work tend to praise it, and tuning a separate one to be skeptical is easier. [Why naive implementations fall short]
- Tell the reviewer to use the running product, clicking through as a user would, not to score one static screenshot. [Frontend design; The architecture]
- Tell the reviewer not to excuse problems it has found. Early versions spotted real issues, then talked themselves into approving. [Running the harness]
- Tell the reviewer to probe edge cases. By default it tested on the surface. [Running the harness]
- Give each criterion a hard threshold, and fail the work if any one falls below it. [The architecture]
- Ask for findings specific enough to act on without more digging, naming the file, line and cause where possible. [Running the harness]
- Agree on what "done" means and how it will be checked before any code is written. [The architecture]
- In a spec, fix the deliverables and the product context, and leave detailed technical choices to the builder. A wrong early detail spreads through the build. [The architecture]
- Have a planning step turn a short request into a full spec. Without one, the builder under-scoped the app. [Removing the sprint construct]
- After each review, have the maker choose: refine if scores are rising, or change direction if they are not. [Frontend design]
- Keep earlier versions. The author sometimes liked a middle iteration best. [Frontend design]
- Add a reviewer when the task is beyond what the model does reliably alone. Inside that range it is wasted cost. [Removing the sprint construct]
- When a new model arrives, remove scaffolding one piece at a time and check the effect. [Iterating on the harness; What comes next]

## Watch out
- One comparison on Opus 4.5: a solo run took 20 minutes and $9 with a broken core feature; the full setup took 6 hours and $200 and worked. [Running the harness]
- On Opus 4.6 the author dropped the sprint split and reviewed once per build round. That run took about 4 hours and $124. [Results from the updated harness]
- Wrapping up early near the context limit was strong on Sonnet 4.5 and largely gone on Opus 4.5. Do not add resets for it by habit. [Why naive implementations fall short; The architecture]
- These are one engineer's experiments, not a controlled study. A reviewer also cannot judge what it cannot sense, such as sound. [Results from the updated harness]
