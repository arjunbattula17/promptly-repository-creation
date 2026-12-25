---
title: "Using LLMs to secure source code"
url: https://claude.com/resources/articles/using-llms-to-secure-source-code
fetch_url: https://claude.com/resources/articles/using-llms-to-secure-source-code
publisher: "Anthropic"
published: "2026-05-27"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Coding in a repo"
when: "Write security review, vulnerability scan or security fix drafts, or split any bug hunt into finding and disproving"
---
# Using LLMs to secure source code

**Use when:** drafts that ask for a security review, vulnerability scan, audit or security fix. Its find-then-disprove split also suits bug hunts.

## Rules
- State the threat model: what is trusted (config files, logged-in clients), what faces the internet, and what does not count as a problem. Missing trust boundaries are the most common cause of false positives. [1. Threat model]
- Give the goal, the reason and what a finding that matters looks like, and leave out how to scan. Long checklists made discovery worse. [3. Discovery]
- To focus on one kind of flaw, describe it, what it does and where it tends to live. [3. Discovery]
- Use past fixes as leads: ask whether each fix was complete and applied everywhere else. [1. Threat model]
- Define the report fields and order them so the reasoning comes before the severity. Allow an early exit for weak findings. [3. Discovery; 5. Triage]
- Separate finding from checking. When one agent did both, it dropped real problems. [4. Verification]
- Give the checker only the finding and the code, not the finder's reasoning. Tell it to assume the finding is false and look for why. [4. Verification]
- Ask for a working proof of concept where a safe test environment exists. Failing to build one does not prove the finding is false. [4. Verification]
- Split a large codebase into areas first. Simply adding more agents gave mostly duplicates. [3. Discovery]
- Merge findings that share a root cause. Rate severity from reachability, attacker control, preconditions, login needed, read or write, and how many are affected. [5. Triage]
- For fixes, ask for a test that fails first, the root cause rather than the one call site, a search for the same flaw elsewhere, and the smallest change with no cleanup. [6. Patching]
- Then check the build, the original exploit, the old tests, and a fresh attack on the patch. [6. Patching]

## Watch out
- Written about Claude Opus in May 2026. Teams reported that an adversarial checker roughly halved non-exploitable findings, and that requiring a proof of concept brought false positives near zero. These are team reports, not a controlled study.
- Common patch failure: a fix so strict that it breaks legitimate use. Ask for a check against that.
- Do not rely on telling an agent it has no network access. Enforce it.
- The page advises that a person owns every patch.
