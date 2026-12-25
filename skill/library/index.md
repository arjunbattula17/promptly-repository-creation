# Library index

133 guides, one line each. Pick by what the draft asks for and open `library/guides/<name>.md`. Usually two to five fit. A line with models in brackets holds advice or results for those models only.

## Target model

- anthropic-gh-opus-5-6-behavior: [Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5] Tune a prompt for Opus 5.6, 5.5 or 5: long agent runs, research, strict lengths, visual work, time estimates. The source says Claude Code does not need the Opus 5.6 lines
- claude-dev-opus-5-6: [Claude Opus 5.6] Hand Opus 5.6 a big job in Claude Code: goal and scoring, drawings, changed requirements, screen control, visuals, how much testing to do
- google-gemini-prompting-strategies: [Google Gemini 3 and Gemini 4 models] Write a prompt that will run on a Gemini model, or decide how independent, careful and talkative an agent should be
- model-claude-effort: Choose an effort level to go with a prompt, or replace wording that tries to control thinking, speed or cost
- model-claude-fable-5-2: [Claude Fable 5.2, Claude Mythos 5.2] Write a Claude Fable 5.2 prompt for long autonomous work, refactoring, planning for other agents or final reports, or trim old rules that have piled up
- model-claude-haiku-5-5: [Claude Haiku 5.5] Write a prompt for a small fast Claude Haiku 5.5 agent, search assistant, support chatbot or low-cost coding agent
- model-claude-opus-5-5: [Claude Opus 5.5] Write prompts for unattended agents, work across several apps, front-end design, dense visuals or pasted text, or update a prompt older than Claude Opus 5.5
- model-claude-opus-5-6: [Claude Opus 5.6] Tune a prompt that will run on Claude Opus 5.6: agentic coding, research, long documents, visuals, strict word limits, calculations or time estimates
- model-claude-opus-5: [Claude Opus 5] Clean up a Claude Opus 5 prompt with verification steps, delegation rules, scope creep or length problems, or write a code review prompt
- model-claude-sonnet-5-6: [Claude Sonnet 5.6] Write a Claude Sonnet 5.6 prompt that must limit questions, unrequested changes or web searches, or that asks for reports, web page edits or handoff summaries
- openai-prompt-engineering: [OpenAI GPT-6.3 Astra and other OpenAI models] Write a prompt that will run on an OpenAI model, or a developer message for an application built on one
- paper-cot-reasoning-models: [o3-mini, o4-mini, Gemini 2.5 Flash; also GPT-4o, GPT-4o mini, Claude Sonnet 3.5, Gemini 1.5 Pro and 2.0 Flash] Decide whether to keep or add "think step by step" for a model that reasons before it answers

## Finding the gaps

- anthropic-eng-agents-judgment-calls: Draft prompts for analysis, advice or planning where several choices are reasonable and the person should make them
- anthropic-gh-doc-coauthoring: Ask for a proposal, spec, decision document or other substantial writing. Good source of questions to ask
- anthropic-gh-feature-dev: Ask for a new feature in an existing codebase, mainly when details are missing. Good source of questions to ask
- anthropic-gh-prompt-audit: Improve an existing prompt, CLAUDE.md, skill or tool description, or check a finished draft for wording that current Claude models handle badly. Best single guide in this group for Opus 5.6
- claude-blog-finding-unknowns: [Claude Fable 5] Plan the interview when the user is new to the area, cannot describe what good looks like, or has not noticed what is missing
- openai-prompt-checkers: Checking a draft for contradictions, loose output formats and examples that break its own rules
- paper-ambig-swe: Decide what a coding agent should look up for itself and what it should ask the user
- paper-is-that-clear: Interview a user without leaving them too confident in the result, and flag what they still need to check
- paper-underspecified-prompts: Decide which missing requirements to ask about and state, and which to leave to the model's defaults
- speckit-checklist: Checking a finished draft for gaps, vague words and conflicts before it is run
- speckit-clarify: Finding what a draft leaves out and writing clear questions that a person can answer in seconds
- speckit-specify: Turning a one-line feature idea into a full specification, and deciding which gaps to ask about and which to fill with a stated default

## General writing of prompts

- anthropic-adaptive-thinking: Fixing drafts that try to control how hard Claude thinks, or tasks that got a shallow or an overlong response
- anthropic-cost-and-intelligence: Cleaning up an old or overbuilt prompt for a newer model, or writing for long, costly or high-volume runs
- anthropic-gh-interactive-tutorial: [Claude 3 Haiku, Claude 3 Sonnet (retired models)] Give a vague or messy draft its basic structure, or check which parts of a complex prompt are missing. The README says it is no longer maintained
- anthropic-prompting-best-practices: Writing or repairing almost any prompt for a current Claude model; read this first, then the guide for the model or the task
- anthropic-refusal-categories: Checking a draft for wording or topics that a safety classifier may decline, above all requests to show reasoning
- claude-blog-model-and-effort: Diagnose a bad result, or replace 'try harder' wording with better context, a higher effort setting or another model
- claude-blog-prompt-engineering-2026: Improve almost any general draft, above all one that is vague, has no stated purpose or format, or is loaded with old prompting tricks
- dair-few-shot: Deciding whether to add examples, and choosing and ordering them
- dair-general-tips: A first pass on any short or vague draft
- paper-ask-dont-tell: Turn a stated opinion into a neutral question before asking for advice or a judgment
- paper-expert-personas: Judge whether a line such as "you are a world-class expert" in a draft should stay
- paper-lost-in-multi-turn: Turn a long back-and-forth into one complete prompt, or restart a chat that has gone wrong
- paper-prompt-design-at-scale: Choose between Markdown, plain text, prose and tables, cut a long rule list, or plan a prompt with very long input

## Coding in a repo

- anthropic-eng-april-23-postmortem: [Claude Sonnet 4.6, Claude Opus 4.6, Claude Opus 4.7] Add length limits or brevity rules to coding prompts, or edit a shared system prompt or CLAUDE.md
- anthropic-eng-finding-logic-bugs: Draft a prompt to find bugs that do not crash, or to audit code against rules it should obey
- anthropic-eng-property-based-testing: Ask for tests or a bug hunt in existing code, where false alarms would waste time
- anthropic-gh-code-review-command: Ask Claude to review a pull request or diff and report only what is worth a person's time
- anthropic-gh-find-prove-fix-review: Find real bugs with proof, or fix one reported bug at its cause without patching over it
- claude-blog-ai-native-sdlc-playbook: Shape feature drafts that need an intent, spec or plan before code, bug fixes that need an honest test, and code review instructions
- claude-blog-code-migration: Plan drafts that port a codebase to another language, framework or runtime
- claude-blog-give-claude-context: Fix Claude Code drafts on a real repo that dictate steps, paraphrase an error, or never say when the work is done
- claude-blog-power-user-tips: Decide how a Claude Code result will be proven, for larger features, migrations, bug fixes or redoing a weak first attempt
- claude-blog-secure-source-code: Write security review, vulnerability scan or security fix drafts, or split any bug hunt into finding and disproving
- claude-blog-verification-loops: Define 'checked' concretely in coding drafts, or capture a manual check the user repeats every time
- claude-code-best-practices: Sharpen any coding or repo prompt, above all one that is vague, has no check, uses old habits such as capitals or 'think hard', or will run unattended
- claude-code-prompt-library: Pick the shape of a good short prompt for a known task type, coding or not, and spot the one detail a draft is missing
- claude-code-review-local: Handle drafts that ask for a review of code, a diff, a branch or a pull request, including when to use the command and not a custom prompt
- claude-dev-code-review: Write a REVIEW.md or a repeating review-and-fix prompt that finds real bugs, stays quiet on trivia and stops after a few rounds
- github-agent-tasks: Turning a rough ticket or issue into a task an agent can finish on its own, and deciding whether it is ready to hand over
- openai-codex-prompting: Drafting a request for a precise code edit, or standing instructions for a coding agent
- paper-false-user-claims: Handle a draft that states facts about the code that nobody has checked
- paper-impossiblebench: Stop a coding agent from gaming or editing tests when the tests and the spec may disagree
- paper-senior-swe-bench: Hand an agent a hard bug or an open-ended feature in a large codebase
- vscode-agent-best-practices: Rewriting any vague coding request so the agent knows what to change, where, and how to prove it worked
- vscode-agent-recovery: Rewriting a frustrated follow-up like "try again" or "that is wrong" into a correction the agent can act on
- vscode-bug-fix: Drafting a bug report or "fix this error" prompt, above all when the cause is not known yet
- vscode-refactor: Drafting a cleanup, reorganizing or "make this code nicer" request where nothing visible should change
- vscode-tests: Drafting an "add tests" request, or a request to sort out failing or flaky tests

## Long, unattended or multi-agent work

- anthropic-eng-building-c-compiler: Write prompts for long unattended coding runs or several agents sharing one codebase
- anthropic-eng-building-effective-agents: Choose between one prompt, a fixed sequence of prompts, parallel calls, a review loop or an open-ended agent
- anthropic-eng-claude-code-auto-mode: Draft prompts for unattended runs, or ones that may delete, push, deploy, share or use credentials
- anthropic-eng-effective-context-engineering-for-ai-agents: Decide how much background, which files and how many examples go into a prompt, and plan tasks that will outlast one context window
- anthropic-eng-effective-harnesses-for-long-running-agents: Write prompts for builds that span several sessions, or where earlier runs stopped half-done or claimed to be finished
- anthropic-eng-harness-design-long-running-apps: Write criteria for subjective work such as design, set up a separate reviewer, or decide how much structure a long build needs
- anthropic-eng-long-running-claude: Write a CLAUDE.md or prompt for a multi-day technical project such as reimplementing a solver, porting old code or debugging against a reference
- claude-blog-fold-subagents: Decide whether a draft should ask for subagents or a multi-agent design, or whether one agent with skills and tools is enough
- claude-blog-loops: Set a stopping point for long-running, iterative or recurring Claude Code work
- claude-blog-multi-agent-when: Write a verifier that cannot approve work after a token check, or judge whether a draft needs several agents at all
- claude-blog-session-management: Write a brief for a fresh session, or a draft that continues or hands over earlier work
- claude-code-goal: Write a /goal condition for a long task with an end state that can be checked, or for a run that should continue without a prompt at each step
- claude-code-headless: Prepare a prompt that will run through claude -p, CI or a script where nobody can answer questions
- claude-code-permission-modes: Word limits and approvals in drafts that touch pushes, deploys, deletes, secrets, shared systems or outside services, or that want a plan first
- claude-code-sub-agents: Decide whether a draft needs a helper agent, and write the delegation or the agent file so it stands on its own
- claude-code-workflows: Write prompts that cover many files or sources, need findings cross-checked, or repeat rounds until nothing new appears
- claude-dev-rethinking-best-practices: Write a prompt for a long Claude Code run nobody watches: definition of done, tests first, limits, blockers, pull request report, split tasks
- claude-dev-unhobbling-harnesses: Cut lines from an agent prompt that add cost without better results: repeat checks, forced delegation, fixed steps, 'be careful', tight budgets
- github-lean-agent-prompts: Cutting retries, scope drift and wasted exploration in an agent prompt, or splitting one long job into phases
- openai-codex-execplans: Drafting a plan document that a fresh agent must be able to carry out alone over many hours
- paper-specbench: Define done for a large build when passing the visible tests is not enough

## Research, analysis and writing

- anthropic-eng-ai-assistance-coding-skills: Shape a prompt when the person wants to learn or understand something, not only get it done
- anthropic-eng-claude-shaped-science: Ask Claude to find or solve research problems, or handle results that keep coming back as done with a caveat
- anthropic-eng-multi-agent-research-system: Draft research prompts, prompts that delegate to subagents, or a rubric for judging free-form reports
- anthropic-eng-vibe-physics: [Claude Opus 4.5] Draft prompts for long analysis, research or derivations where a confident but wrong result is the main risk
- anthropic-gh-adversarial-verifier: Ask a second agent to check a proof, argument or analysis where a confident wrong answer is costly
- anthropic-gh-research-agent-prompts: Ask for deep research, or delegate parts of a task to subagents
- anthropic-reduce-hallucinations: Writing prompts that make factual claims, summarize sources, or feed a decision where a wrong fact is costly
- claude-blog-cowork-prompt-examples: Fill out thin non-coding drafts such as 'summarize this' or 'draft an update' with sources, scope and an output spec
- claude-blog-fable-5-cowork: [Claude Fable 5] Hand over a whole non-coding job, such as a budget, board deck, due diligence or customer research synthesis
- claude-blog-finance-narrative: Write drafts for board decks, monthly reviews and variance commentary, where words and numbers must agree
- claude-blog-opus-5-5-knowledge-work: [Claude Opus 5.5] Write non-coding drafts for research, analysis, memos, reports, spreadsheets and decks, and remove habits left from older models
- claude-blog-self-service-analytics: Pin down metrics, sources and time windows in data analysis, SQL and dashboard drafts
- dair-deep-research: [OpenAI Deep Research (o3, o4-mini)] Drafts for long web research, market comparisons or literature reviews
- openai-chatgpt-everyday-prompting: Drafts for everyday knowledge work: summaries, emails, document searches, memo reviews and market research
- paper-context-not-craft: Ask for advice or a recommendation on a decision with no single right answer, at work or elsewhere

## Documents, images and data

- anthropic-gh-classification: Sort items into categories: tickets, emails, feedback, documents
- anthropic-gh-summarization: Summarise long, legal or technical documents, one or many
- anthropic-legal-summarization: Writing prompts that summarize contracts, policies, reports or other long documents
- anthropic-pdf-support: Writing prompts that ask questions about, or extract data from, a PDF
- anthropic-vision: Writing prompts that include screenshots, photos, charts or scanned pages
- openai-image-generation: [gpt-image-2, gpt-image-1.5, gpt-image-1, gpt-image-1-mini] Drafts for generating or editing images: ads, infographics, mockups, logos, product shots and slides

## Interfaces and visual work

- anthropic-computer-use-tool: Writing prompts that have Claude click, type or test in a desktop app or browser through screenshots
- anthropic-gh-frontend-design-skill: Ask for a web page, landing page, dashboard or other interface that should not look generic
- claude-blog-artifact-lifespan: Settle how long a dashboard, tracker, brief or decision page must last, which sets its data source and upkeep
- claude-blog-design-designer: Shape drafts for mockups, prototypes, decks and one-pagers, including dictated ones and ones where the user cannot describe the look

## Defining and checking "done"

- anthropic-define-outcomes: Telling an agent what done looks like, or writing a rubric for a separate reviewer to grade against
- anthropic-define-success-and-evals: Giving a draft a measurable finish line, or writing a prompt that grades, scores or tests other output
- anthropic-eng-demystifying-evals-for-ai-agents: Write acceptance criteria, test tasks, grading rubrics or LLM-judge prompts for code, support, research or computer use
- anthropic-gh-eval-design: Design an eval, test set, scoring rubric or LLM judge, or compare two versions in a way that can be trusted
- anthropic-gh-writing-rubrics: Define what done means for a deliverable, or have a second agent check a report, brief or other artifact
- claude-dev-verification: Pick the right check for a coding draft: end-to-end, property or old-versus-new tests, running the app, and when to stop retrying
- openai-prompt-regression-tests: Fixing a prompt that gave a wrong answer, or asking an agent to improve a prompt from failed cases
- paper-baitbench: Write a goal around a score or metric so the agent cannot win with a shortcut
- paper-cannot-self-correct: Replace a request to double-check with a check that brings in new evidence
- paper-constraint-saturation: Decide how many hard limits one output can carry, and which of them need a check afterwards
- paper-overclaiming: Ask for a full review of many files and get an honest account of what was read
- paper-self-other-labels: Ask for a review of work without telling the reviewer who made it
- promptfoo-llm-judge: Writing a prompt that grades, scores or compares other AI output, or a clear pass/fail check for subjective work

## Prompts that other people or systems reuse

- anthropic-define-tools: Writing prompts that define tools or MCP servers, or that need Claude to pick the right tool
- anthropic-eng-writing-tools-for-agents: Draft prompts that ask for a tool, MCP server or CLI an agent will use, or write realistic test prompts for one
- anthropic-gh-agent-system-prompts: Write the system prompt of a Claude Code subagent or another agent that works alone
- anthropic-gh-metaprompt: Turn a one-line task into a reusable single-turn prompt template with inputs that change each time
- anthropic-gh-skill-creator: Write or revise a skill, slash command or any prompt that will be reused many times on different inputs
- anthropic-increase-consistency: Writing prompts that run many times and must give the same shape, facts or character each time
- anthropic-mitigate-jailbreaks: Writing prompts that will read web pages, emails, uploads or tool output, or that face users who may try to break the rules
- anthropic-skill-authoring: Writing a Skill, a slash command, or any reusable instruction file that Claude loads later
- claude-blog-steering-claude-code: Sort standing rules in a draft ('always', 'never', 'every time') into the prompt, CLAUDE.md, a skill or a hook
- claude-code-memory: Write CLAUDE.md, AGENTS.md or rules text, or move standing rules out of a prompt that keeps repeating them
- claude-code-skills: Turn a prompt that will be reused into a skill or slash command, or write a prompt that starts or mentions a skill
- paper-agents-md: Write or trim an AGENTS.md or CLAUDE.md file, or decide how much repo background a coding prompt needs
