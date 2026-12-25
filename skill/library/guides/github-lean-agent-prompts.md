---
title: "Optimizing your AI usage to maximize efficiency and reduce cost"
url: https://docs.github.com/en/copilot/tutorials/optimize-ai-usage
fetch_url: https://raw.githubusercontent.com/github/docs/main/content/copilot/tutorials/optimize-ai-usage.md
publisher: "GitHub"
published: "not shown"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Long, unattended or multi-agent work"
when: "Cutting retries, scope drift and wasted exploration in an agent prompt, or splitting one long job into phases"
---
# Optimizing your AI usage to maximize efficiency and reduce cost

**Use when:** Cutting retries, scope drift and wasted exploration in an agent prompt, or splitting one long job into phases.

## Rules
- Define the task fully: what the issue is, where it happens, and what the expected outcome looks like. [2. Provide clear guidance in your prompts]
- Give context you already have up front: files, services, logs, errors and inputs. This saves the agent from looking for them. [2. Provide clear guidance in your prompts]
- Say what "done" looks like. Without a stopping point, agents may add commits, refactor unrelated code or widen the scope. [2. Provide clear guidance in your prompts]
- Do not cut useful guidance to save tokens. The page says the extra text costs little and can sharply reduce the number of runs. [2. Provide clear guidance in your prompts]
- Split big work into research, plan and implement. Give each phase only what it needs, and start a new session between phases. [6. Research, plan, then implement]
- Write the plan or specification down before any change is made, so the next phase can run from it. [6. Research, plan, then implement]
- Start a new conversation when the problem changes, because a long thread carries its whole history into every request. [3. Keep your context lean]
- When compacting a long session, name the part to keep. [3. Keep your context lean]
- Ask for checks that pass or fail, such as unit tests, linters and security scans, so the agent gets a clear signal at each step. [8. Add deterministic guardrails]
- In standing instructions, include required libraries and patterns, mistakes the agent keeps making, output expectations, team conventions, and build, test and lint commands. [7. Utilize learnings]
- Leave out long generic documentation, one-off preferences, and AI-written guidance that does not match the real system. [7. Utilize learnings]

## Watch out
- Model, credit, cache and slash-command advice on this page is specific to GitHub Copilot and its billing.
- The page says too much reasoning can make some execution-heavy work worse, but gives no figures. Use the effort guide for the model you are running.
- The page is mainly about cost. Only the parts that change how a prompt is written are listed here.
