---
title: "Prompt Design - Best Practices"
url: https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/intro_prompt_design.ipynb
fetch_url: https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/prompts/intro_prompt_design.ipynb
publisher: "Google Cloud"
published: "not shown"
read: 2026-12-25
scope: general
license: "Apache-2.0"
group: "Target model"
when: "Tightening a wordy or generic draft, or writing prompts that must stay inside supplied text"
---
# Prompt Design - Best Practices

**Use when:** Tightening a wordy or generic draft, or writing prompts that must stay inside supplied text.

## Rules
- Cut filler and ask directly. A direct "suggest a name for a flower shop" beats a long polite question. [Be concise]
- Replace broad topics with a defined ask, such as a list of ways Earth differs from other planets. [Be specific, and well-defined]
- Ask for one task at a time; split unrelated questions. [Ask one task at a time]
- When you need predictable output, offer options to choose from and ask why. Keep it open-ended for brainstorming. [Turn generative tasks into classification tasks]
- One to five examples are usually enough. Choose representative ones and match the real mix of classes. [Improve response quality by including examples]
- Do not rely on "give a citation" to stop invention; citations can be false too. [Watch out for hallucinations]
- Give a scoped assistant its mission, a check against it before answering, and a fixed reply for anything outside. [Using system instructions]
- Avoid a bare "do not infer". Say that calculation and deduction from the text are expected and outside facts are not allowed. [Gemini Helium tip I]
- For something the model may not know or be able to reach, ask it to verify access first, then answer, or state that it has no information and stop. [Gemini Helium tip II]
- Put the core request and the most critical limits last, especially prohibitions and word counts. [Gemini Helium tip III]
- Keep the persona from clashing with the instructions; the model may favour the persona. [Gemini Helium tip IV]
- For a hypothetical that contradicts reality, say the supplied context is the only source of truth. [Gemini Helium tip V]
- With very long material, place the question after it and refer to the entire document, asking for all relevant parts to be combined. [Gemini Helium tip VI]
- Ask openly for a chatty voice if you want one; the default is brief. [Gemini Helium tip VII]

## Watch out
- Tips I to VII describe Gemini Helium. The source does not test them on Claude. [Tips I to VII]
- Too many examples can make the model over-fit to them and lower quality. [Improve response quality by including examples]
- OpenAI's GPT-4.1 guide puts a single set of instructions before long context, the opposite of tips III and VI.
- No measurements are given; the tips are shown by example only.
- Scope: the basics were run on Gemini 2.5 Flash.
