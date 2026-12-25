---
title: "Prompt engineering for GitHub Copilot"
url: https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering
fetch_url: https://raw.githubusercontent.com/github/docs/main/content/copilot/concepts/prompting-and-context/prompt-engineering.md
publisher: "GitHub"
published: "not shown"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Coding in a repo"
when: "Tightening a short or vague coding request: ordering it, adding examples, and removing unclear words like \"this\""
---
# Prompt engineering for GitHub Copilot

**Use when:** Tightening a short or vague coding request: ordering it, adding examples, and removing unclear words like "this".

## Rules
- Open with one broad sentence on the goal, then list the specific requirements under it. [Start general, then get specific]
- Put the most important requirements first. GitHub says Copilot gives extra weight to the beginning and end of a prompt. [Start general, then get specific]
- Give a sample input with its expected output whenever the format or edge cases could be read two ways. List every accepted variant if there are several, such as date formats. [Give examples]
- Use unit tests as the example: ask for the tests first, then ask for code that satisfies them. [Give examples]
- Split a large build into small functions or steps that each do one thing, and ask for them one by one. [Break complex tasks into simpler tasks]
- Replace "this", "it" and "that" with the function name, file name, or "your last response". [Avoid ambiguity]
- Name the library to use. If it is uncommon, add a sentence on what it does. [Avoid ambiguity]
- State a rule as a plain instruction instead of a reminder about a rule: "Return the result as JSON" instead of "Remember to always return JSON". [Avoid ambiguity]
- For an agent working alone, give the objective, the acceptance criteria and the relevant files. Attach a screenshot or mockup when looks matter. [Provide relevant context]
- If earlier discussion matters and the task will start in a new session, write that background into the prompt. [Provide relevant context]
- Keep lasting rules in the repository's instruction file and only task-specific ones in the prompt. [Provide relevant context]
- Start a new conversation for a new task so old turns do not steer it. [Keep history relevant]

## Watch out
- Written for GitHub Copilot in all the places it runs (app, CLI, editor and website), with no model named. It reports no measurements for any of this advice.
- Step-by-step splitting is general advice here. Check the guide for the model you are running before cutting a task into many separate prompts.
