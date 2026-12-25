# Library index

118 guides, one line each. Pick by what the draft asks for and open `library/guides/<name>.md`. Usually two to five fit. A line that starts with a model name holds advice for that model only.

## Target model

- [anthropic-gh-opus-5-6-behavior](guides/anthropic-gh-opus-5-6-behavior.md): [Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5] Tune a prompt for Opus 5.6, 5.5 or 5: long agent runs, research, strict lengths, visual work, time estimates. The source says Claude Code does not need the Opus 5.6 lines
- [dair-reasoning-models](guides/dair-reasoning-models.md): [reasoning models such as o3, Gemini 2.5 Pro, Claude 3.7 Sonnet and Claude 4] Writing for a model that thinks before it answers
- [google-prompt-design-best-practices](guides/google-prompt-design-best-practices.md): Tightening a wordy or generic draft, or writing prompts that must stay inside supplied text
- [model-claude-effort](guides/model-claude-effort.md): Choose an effort level to go with a prompt, or replace wording that tries to control thinking, speed or cost
- [model-claude-fable-5-2](guides/model-claude-fable-5-2.md): [Claude Fable 5.2, Claude Mythos 5.2] Write a Claude Fable 5.2 prompt for long autonomous work, refactoring, planning for other agents or final reports, or trim old rules that have piled up
- [model-claude-haiku-5-5](guides/model-claude-haiku-5-5.md): [Claude Haiku 5.5] Write a prompt for a small fast Claude Haiku 5.5 agent, search assistant, support chatbot or low-cost coding agent
- [model-claude-opus-5-5](guides/model-claude-opus-5-5.md): [Claude Opus 5.5] Write prompts for unattended agents, work across several apps, front-end design, dense visuals or pasted text, or update a prompt older than Claude Opus 5.5
- [model-claude-opus-5-6](guides/model-claude-opus-5-6.md): [Claude Opus 5.6] Tune a prompt that will run on Claude Opus 5.6: agentic coding, research, long documents, visuals, strict word limits, calculations or time estimates
- [model-claude-opus-5](guides/model-claude-opus-5.md): [Claude Opus 5] Clean up a Claude Opus 5 prompt with verification steps, delegation rules, scope creep or length problems, or write a code review prompt
- [model-claude-sonnet-5-6](guides/model-claude-sonnet-5-6.md): [Claude Sonnet 5.6] Write a Claude Sonnet 5.6 prompt that must limit questions, unrequested changes or web searches, or that asks for reports, web page edits or handoff summaries
- [openai-gpt-5-prompting](guides/openai-gpt-5-prompting.md): [GPT-5] Tuning how independent a coding or tool-using agent should be, and finding contradictions in a long prompt

## Finding the gaps

- [anthropic-eng-agents-judgment-calls](guides/anthropic-eng-agents-judgment-calls.md): Draft prompts for analysis, advice or planning where several choices are reasonable and the person should make them
- [anthropic-gh-doc-coauthoring](guides/anthropic-gh-doc-coauthoring.md): Ask for a proposal, spec, decision document or other substantial writing. Good source of questions to ask
- [anthropic-gh-feature-dev](guides/anthropic-gh-feature-dev.md): Ask for a new feature in an existing codebase, mainly when details are missing. Good source of questions to ask
- [anthropic-gh-prompt-audit](guides/anthropic-gh-prompt-audit.md): Improve an existing prompt, CLAUDE.md, skill or tool description, or check a finished draft for wording that current Claude models handle badly. Best single guide in this group for Opus 5.6
- [claude-blog-finding-unknowns](guides/claude-blog-finding-unknowns.md): [Claude Fable 5] Plan the interview when the user is new to the area, cannot describe what good looks like, or has not noticed what is missing
- [openai-prompt-checkers](guides/openai-prompt-checkers.md): Checking a draft for contradictions, loose output formats and examples that break its own rules
- [speckit-analyze](guides/speckit-analyze.md): Reviewing a long prompt, or a spec with its plan and task list, for contradictions, duplicates and requirements nobody will act on
- [speckit-checklist](guides/speckit-checklist.md): Checking a finished draft for gaps, vague words and conflicts before it is run
- [speckit-clarify](guides/speckit-clarify.md): Finding what a draft leaves out and writing clear questions that a person can answer in seconds
- [speckit-specify](guides/speckit-specify.md): Turning a one-line feature idea into a full specification, and deciding which gaps to ask about and which to fill with a stated default

## General writing of prompts

- [anthropic-adaptive-thinking](guides/anthropic-adaptive-thinking.md): Fixing drafts that try to control how hard Claude thinks, or tasks that got a shallow or an overlong response
- [anthropic-cost-and-intelligence](guides/anthropic-cost-and-intelligence.md): Cleaning up an old or overbuilt prompt for a newer model, or writing for long, costly or high-volume runs
- [anthropic-gh-interactive-tutorial](guides/anthropic-gh-interactive-tutorial.md): [Claude 3 Haiku, Claude 3 Sonnet (retired models)] Give a vague or messy draft its basic structure, or check which parts of a complex prompt are missing. The README says it is no longer maintained
- [anthropic-prompting-best-practices](guides/anthropic-prompting-best-practices.md): Writing or repairing almost any prompt for a current Claude model; read this first, then the guide for the model or the task
- [anthropic-refusal-categories](guides/anthropic-refusal-categories.md): Checking a draft for wording or topics that a safety classifier may decline, above all requests to show reasoning
- [claude-blog-model-and-effort](guides/claude-blog-model-and-effort.md): Diagnose a bad result, or replace 'try harder' wording with better context, a higher effort setting or another model
- [claude-blog-prompt-engineering-2026](guides/claude-blog-prompt-engineering-2026.md): Improve almost any general draft, above all one that is vague, has no stated purpose or format, or is loaded with old prompting tricks
- [dair-few-shot](guides/dair-few-shot.md): Deciding whether to add examples, and choosing and ordering them
- [dair-general-tips](guides/dair-general-tips.md): A first pass on any short or vague draft
- [dair-prompt-chaining](guides/dair-prompt-chaining.md): A draft that packs several operations into one request, especially questions about a long document

## Coding in a repo

- [anthropic-eng-april-23-postmortem](guides/anthropic-eng-april-23-postmortem.md): [Claude Sonnet 4.6, Claude Opus 4.6, Claude Opus 4.7] Add length limits or brevity rules to coding prompts, or edit a shared system prompt or CLAUDE.md
- [anthropic-eng-finding-logic-bugs](guides/anthropic-eng-finding-logic-bugs.md): Draft a prompt to find bugs that do not crash, or to audit code against rules it should obey
- [anthropic-eng-property-based-testing](guides/anthropic-eng-property-based-testing.md): Ask for tests or a bug hunt in existing code, where false alarms would waste time
- [anthropic-gh-code-review-command](guides/anthropic-gh-code-review-command.md): Ask Claude to review a pull request or diff and report only what is worth a person's time
- [anthropic-gh-find-prove-fix-review](guides/anthropic-gh-find-prove-fix-review.md): Find real bugs with proof, or fix one reported bug at its cause without patching over it
- [claude-blog-ai-native-sdlc-playbook](guides/claude-blog-ai-native-sdlc-playbook.md): Shape feature drafts that need an intent, spec or plan before code, bug fixes that need an honest test, and code review instructions
- [claude-blog-code-migration](guides/claude-blog-code-migration.md): Plan drafts that port a codebase to another language, framework or runtime
- [claude-blog-give-claude-context](guides/claude-blog-give-claude-context.md): Fix Claude Code drafts on a real repo that dictate steps, paraphrase an error, or never say when the work is done
- [claude-blog-power-user-tips](guides/claude-blog-power-user-tips.md): Decide how a Claude Code result will be proven, for larger features, migrations, bug fixes or redoing a weak first attempt
- [claude-blog-secure-source-code](guides/claude-blog-secure-source-code.md): Write security review, vulnerability scan or security fix drafts, or split any bug hunt into finding and disproving
- [claude-blog-verification-loops](guides/claude-blog-verification-loops.md): Define 'checked' concretely in coding drafts, or capture a manual check the user repeats every time
- [claude-code-best-practices](guides/claude-code-best-practices.md): Sharpen any coding or repo prompt, above all one that is vague, has no check, uses old habits such as capitals or 'think hard', or will run unattended
- [claude-code-prompt-library](guides/claude-code-prompt-library.md): Pick the shape of a good short prompt for a known task type, coding or not, and spot the one detail a draft is missing
- [claude-code-review-local](guides/claude-code-review-local.md): Handle drafts that ask for a review of code, a diff, a branch or a pull request, including when to use the command and not a custom prompt
- [github-agent-tasks](guides/github-agent-tasks.md): Turning a rough ticket or issue into a task an agent can finish on its own, and deciding whether it is ready to hand over
- [github-copilot-prompting](guides/github-copilot-prompting.md): Tightening a short or vague coding request: ordering it, adding examples, and removing unclear words like "this"
- [openai-codex-prompting](guides/openai-codex-prompting.md): Drafting a request for a precise code edit, or standing instructions for a coding agent
- [vscode-agent-best-practices](guides/vscode-agent-best-practices.md): Rewriting any vague coding request so the agent knows what to change, where, and how to prove it worked
- [vscode-agent-recovery](guides/vscode-agent-recovery.md): Rewriting a frustrated follow-up like "try again" or "that is wrong" into a correction the agent can act on
- [vscode-bug-fix](guides/vscode-bug-fix.md): Drafting a bug report or "fix this error" prompt, above all when the cause is not known yet
- [vscode-refactor](guides/vscode-refactor.md): Drafting a cleanup, reorganizing or "make this code nicer" request where nothing visible should change
- [vscode-tests](guides/vscode-tests.md): Drafting an "add tests" request, or a request to sort out failing or flaky tests

## Long, unattended or multi-agent work

- [anthropic-eng-building-c-compiler](guides/anthropic-eng-building-c-compiler.md): Write prompts for long unattended coding runs or several agents sharing one codebase
- [anthropic-eng-building-effective-agents](guides/anthropic-eng-building-effective-agents.md): Choose between one prompt, a fixed sequence of prompts, parallel calls, a review loop or an open-ended agent
- [anthropic-eng-claude-code-auto-mode](guides/anthropic-eng-claude-code-auto-mode.md): Draft prompts for unattended runs, or ones that may delete, push, deploy, share or use credentials
- [anthropic-eng-effective-context-engineering-for-ai-agents](guides/anthropic-eng-effective-context-engineering-for-ai-agents.md): Decide how much background, which files and how many examples go into a prompt, and plan tasks that will outlast one context window
- [anthropic-eng-effective-harnesses-for-long-running-agents](guides/anthropic-eng-effective-harnesses-for-long-running-agents.md): Write prompts for builds that span several sessions, or where earlier runs stopped half-done or claimed to be finished
- [anthropic-eng-harness-design-long-running-apps](guides/anthropic-eng-harness-design-long-running-apps.md): Write criteria for subjective work such as design, set up a separate reviewer, or decide how much structure a long build needs
- [anthropic-eng-long-running-claude](guides/anthropic-eng-long-running-claude.md): Write a CLAUDE.md or prompt for a multi-day technical project such as reimplementing a solver, porting old code or debugging against a reference
- [claude-blog-fold-subagents](guides/claude-blog-fold-subagents.md): Decide whether a draft should ask for subagents or a multi-agent design, or whether one agent with skills and tools is enough
- [claude-blog-loops](guides/claude-blog-loops.md): Set a stopping point for long-running, iterative or recurring Claude Code work
- [claude-blog-multi-agent-when](guides/claude-blog-multi-agent-when.md): Write a verifier that cannot approve work after a token check, or judge whether a draft needs several agents at all
- [claude-blog-session-management](guides/claude-blog-session-management.md): Write a brief for a fresh session, or a draft that continues or hands over earlier work
- [claude-code-goal](guides/claude-code-goal.md): Write a /goal condition for a long task with an end state that can be checked, or for a run that should continue without a prompt at each step
- [claude-code-headless](guides/claude-code-headless.md): Prepare a prompt that will run through claude -p, CI or a script where nobody can answer questions
- [claude-code-permission-modes](guides/claude-code-permission-modes.md): Word limits and approvals in drafts that touch pushes, deploys, deletes, secrets, shared systems or outside services, or that want a plan first
- [claude-code-sub-agents](guides/claude-code-sub-agents.md): Decide whether a draft needs a helper agent, and write the delegation or the agent file so it stands on its own
- [claude-code-workflows](guides/claude-code-workflows.md): Write prompts that cover many files or sources, need findings cross-checked, or repeat rounds until nothing new appears
- [github-lean-agent-prompts](guides/github-lean-agent-prompts.md): Cutting retries, scope drift and wasted exploration in an agent prompt, or splitting one long job into phases
- [openai-codex-execplans](guides/openai-codex-execplans.md): Drafting a plan document that a fresh agent must be able to carry out alone over many hours
- [openai-codex-goals](guides/openai-codex-goals.md): Turning a vague long-running objective such as "make it faster" or "reproduce this paper" into a finish line that can be checked

## Research, analysis and writing

- [anthropic-eng-ai-assistance-coding-skills](guides/anthropic-eng-ai-assistance-coding-skills.md): Shape a prompt when the person wants to learn or understand something, not only get it done
- [anthropic-eng-claude-shaped-science](guides/anthropic-eng-claude-shaped-science.md): Ask Claude to find or solve research problems, or handle results that keep coming back as done with a caveat
- [anthropic-eng-multi-agent-research-system](guides/anthropic-eng-multi-agent-research-system.md): Draft research prompts, prompts that delegate to subagents, or a rubric for judging free-form reports
- [anthropic-eng-vibe-physics](guides/anthropic-eng-vibe-physics.md): [Claude Opus 4.5] Draft prompts for long analysis, research or derivations where a confident but wrong result is the main risk
- [anthropic-gh-adversarial-verifier](guides/anthropic-gh-adversarial-verifier.md): Ask a second agent to check a proof, argument or analysis where a confident wrong answer is costly
- [anthropic-gh-research-agent-prompts](guides/anthropic-gh-research-agent-prompts.md): Ask for deep research, or delegate parts of a task to subagents
- [anthropic-reduce-hallucinations](guides/anthropic-reduce-hallucinations.md): Writing prompts that make factual claims, summarize sources, or feed a decision where a wrong fact is costly
- [claude-blog-cowork-prompt-examples](guides/claude-blog-cowork-prompt-examples.md): Fill out thin non-coding drafts such as 'summarize this' or 'draft an update' with sources, scope and an output spec
- [claude-blog-fable-5-cowork](guides/claude-blog-fable-5-cowork.md): [Claude Fable 5] Hand over a whole non-coding job, such as a budget, board deck, due diligence or customer research synthesis
- [claude-blog-finance-narrative](guides/claude-blog-finance-narrative.md): Write drafts for board decks, monthly reviews and variance commentary, where words and numbers must agree
- [claude-blog-opus-5-5-knowledge-work](guides/claude-blog-opus-5-5-knowledge-work.md): [Claude Opus 5.5] Write non-coding drafts for research, analysis, memos, reports, spreadsheets and decks, and remove habits left from older models
- [claude-blog-self-service-analytics](guides/claude-blog-self-service-analytics.md): Pin down metrics, sources and time windows in data analysis, SQL and dashboard drafts
- [dair-deep-research](guides/dair-deep-research.md): [OpenAI Deep Research (o3, o4-mini)] Drafts for long web research, market comparisons or literature reviews
- [openai-chatgpt-everyday-prompting](guides/openai-chatgpt-everyday-prompting.md): Drafts for everyday knowledge work: summaries, emails, document searches, memo reviews and market research

## Documents, images and data

- [anthropic-gh-classification](guides/anthropic-gh-classification.md): Sort items into categories: tickets, emails, feedback, documents
- [anthropic-gh-summarization](guides/anthropic-gh-summarization.md): Summarise long, legal or technical documents, one or many
- [anthropic-legal-summarization](guides/anthropic-legal-summarization.md): Writing prompts that summarize contracts, policies, reports or other long documents
- [anthropic-pdf-support](guides/anthropic-pdf-support.md): Writing prompts that ask questions about, or extract data from, a PDF
- [anthropic-vision](guides/anthropic-vision.md): Writing prompts that include screenshots, photos, charts or scanned pages
- [openai-image-generation](guides/openai-image-generation.md): [gpt-image-2, gpt-image-1.5, gpt-image-1, gpt-image-1-mini] Drafts for generating or editing images: ads, infographics, mockups, logos, product shots and slides

## Interfaces and visual work

- [anthropic-computer-use-tool](guides/anthropic-computer-use-tool.md): Writing prompts that have Claude click, type or test in a desktop app or browser through screenshots
- [anthropic-gh-frontend-design-skill](guides/anthropic-gh-frontend-design-skill.md): Ask for a web page, landing page, dashboard or other interface that should not look generic
- [claude-blog-artifact-lifespan](guides/claude-blog-artifact-lifespan.md): Settle how long a dashboard, tracker, brief or decision page must last, which sets its data source and upkeep
- [claude-blog-design-designer](guides/claude-blog-design-designer.md): Shape drafts for mockups, prototypes, decks and one-pagers, including dictated ones and ones where the user cannot describe the look

## Defining and checking "done"

- [anthropic-define-outcomes](guides/anthropic-define-outcomes.md): Telling an agent what done looks like, or writing a rubric for a separate reviewer to grade against
- [anthropic-define-success-and-evals](guides/anthropic-define-success-and-evals.md): Giving a draft a measurable finish line, or writing a prompt that grades, scores or tests other output
- [anthropic-eng-building-strong-safety-evaluations](guides/anthropic-eng-building-strong-safety-evaluations.md): Write a rubric or LLM-judge prompt, a test set for tone or safety, or a comparison report between versions
- [anthropic-eng-demystifying-evals-for-ai-agents](guides/anthropic-eng-demystifying-evals-for-ai-agents.md): Write acceptance criteria, test tasks, grading rubrics or LLM-judge prompts for code, support, research or computer use
- [anthropic-gh-eval-design](guides/anthropic-gh-eval-design.md): Design an eval, test set, scoring rubric or LLM judge, or compare two versions in a way that can be trusted
- [anthropic-gh-generate-test-cases](guides/anthropic-gh-generate-test-cases.md): Create sample inputs or few-shot examples for a prompt template when real ones are missing or private
- [anthropic-gh-writing-rubrics](guides/anthropic-gh-writing-rubrics.md): Define what done means for a deliverable, or have a second agent check a report, brief or other artifact
- [openai-evaluation-flywheel](guides/openai-evaluation-flywheel.md): Improving a prompt that will run many times on varied inputs, or writing a judge prompt
- [openai-prompt-regression-tests](guides/openai-prompt-regression-tests.md): Fixing a prompt that gave a wrong answer, or asking an agent to improve a prompt from failed cases
- [promptfoo-llm-judge](guides/promptfoo-llm-judge.md): Writing a prompt that grades, scores or compares other AI output, or a clear pass/fail check for subjective work

## Prompts that other people or systems reuse

- [anthropic-define-tools](guides/anthropic-define-tools.md): Writing prompts that define tools or MCP servers, or that need Claude to pick the right tool
- [anthropic-eng-writing-tools-for-agents](guides/anthropic-eng-writing-tools-for-agents.md): Draft prompts that ask for a tool, MCP server or CLI an agent will use, or write realistic test prompts for one
- [anthropic-gh-agent-system-prompts](guides/anthropic-gh-agent-system-prompts.md): Write the system prompt of a Claude Code subagent or another agent that works alone
- [anthropic-gh-metaprompt](guides/anthropic-gh-metaprompt.md): Turn a one-line task into a reusable single-turn prompt template with inputs that change each time
- [anthropic-gh-skill-creator](guides/anthropic-gh-skill-creator.md): Write or revise a skill, slash command or any prompt that will be reused many times on different inputs
- [anthropic-increase-consistency](guides/anthropic-increase-consistency.md): Writing prompts that run many times and must give the same shape, facts or character each time
- [anthropic-mitigate-jailbreaks](guides/anthropic-mitigate-jailbreaks.md): Writing prompts that will read web pages, emails, uploads or tool output, or that face users who may try to break the rules
- [anthropic-skill-authoring](guides/anthropic-skill-authoring.md): Writing a Skill, a slash command, or any reusable instruction file that Claude loads later
- [claude-blog-steering-claude-code](guides/claude-blog-steering-claude-code.md): Sort standing rules in a draft ('always', 'never', 'every time') into the prompt, CLAUDE.md, a skill or a hook
- [claude-code-memory](guides/claude-code-memory.md): Write CLAUDE.md, AGENTS.md or rules text, or move standing rules out of a prompt that keeps repeating them
- [claude-code-skills](guides/claude-code-skills.md): Turn a prompt that will be reused into a skill or slash command, or write a prompt that starts or mentions a skill
- [dair-context-engineering](guides/dair-context-engineering.md): Standing instructions for an agent that plans, searches, uses tools or hands work to subagents
