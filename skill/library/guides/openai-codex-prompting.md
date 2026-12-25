---
title: "Codex prompting guide"
url: https://github.com/openai/openai-cookbook/blob/main/examples/codex/codex_prompting_guide.md
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/codex/codex_prompting_guide.md
publisher: "OpenAI"
published: "2026-02-25 (registry.yaml in the repo)"
read: 2026-12-25
scope: general
license: "MIT"
group: "Coding in a repo"
when: "Drafting a request for a precise code edit, or standing instructions for a coding agent"
---
# Codex prompting guide

**Use when:** Drafting a request for a precise code edit, or standing instructions for a coding agent.

## Rules
- Describe what a person should see and what a test can check. "Add a cancel button" leaves open whether it goes back, closes a dialog or logs an event, so a valid patch can still be wrong. [Introduction]
- Name the file, the insertion point and a nearby element to copy for style (indentation, quoting, attributes), then say everything else stays unchanged. [Recommended starter prompt]
- Keep standing agreements apart from the task. Standing: read relevant files and tests first, follow existing patterns, keep unrelated changes, make the smallest complete change, run checks, read the final diff. [Recommended starter prompt]
- Tell the agent to ask before editing when a missing decision would change what users see. [Recommended starter prompt]
- Ask for a closing report: what changed, which checks ran, and what could not be verified. [Recommended starter prompt]
- Include only instructions that match the tools and permissions the agent really has. [Recommended starter prompt]
- Put lasting repository conventions (test command, where shared components live, generated files to leave alone) in the project instruction file, and keep details of this one change in the task. [Using AGENTS.md]
- If the edit always has the same shape, narrow the tool or the location instead of adding more prose. [Tools; Troubleshooting]
- State what must not change and check it: a patch can add the right line and still delete a neighbour. [Apply patch; Troubleshooting]
- For longer runs, give a stopping condition: stop on failure, or when the task is complete and the checks pass. Set limits on turns, time and tool use. [Running a longer task]
- Let independent reads run together, but make tests wait for the patch and edit one file serially. [Parallel tool calling]
- When passing a long log, keep the failing command, exit code, first useful error and nearby lines, and mark what was cut. [Tool response truncation]
- If the agent asks for information it should have, attach the file or name the read tool. If it explores too long, give it a concrete point to stop. [Troubleshooting]
- Change one instruction at a time and rerun the same few tasks, comparing correct results, extra edits, tool calls and time. [Troubleshooting]

## Watch out
- Written for people building agents on the Responses API. Its advice on apply_patch, phase metadata and compaction applies to API callers and does not carry over to a Claude Code prompt.
- A prompt alone cannot restrict file or shell access. Permissions have to be enforced outside the prompt. [Running a longer task]
- AGENTS.md is the Codex file name. The source does not discuss other agents' instruction files.
- Scope: examples run on gpt-6.3-astra.
