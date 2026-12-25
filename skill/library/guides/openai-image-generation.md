---
title: "GPT Image Generation Models Prompting Guide"
url: https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/multimodal/image-gen-models-prompting-guide.ipynb
fetch_url: https://raw.githubusercontent.com/openai/openai-cookbook/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/multimodal/image-gen-models-prompting-guide.ipynb
publisher: "OpenAI"
published: "2026-04-21 (registry.yaml in the repo)"
read: 2026-12-25
scope: model-specific
models: "gpt-image-2, gpt-image-1.5, gpt-image-1, gpt-image-1-mini"
license: "MIT"
group: "Documents, images and data"
when: "Drafts for generating or editing images: ads, infographics, mockups, logos, product shots and slides"
---
# GPT Image Generation Models Prompting Guide

**Use when:** Drafts for generating or editing images: ads, infographics, mockups, logos, product shots and slides.

## Rules
- Order it as scene, subject, key details, constraints, and name the intended use (ad, UI mock, infographic) to set polish. [Prompting Fundamentals]
- Name the medium, materials and textures. For photographic results include the word "photorealistic"; treat camera specs as a loose hint. [Prompting Fundamentals]
- Specify framing, viewpoint, lighting and placement of key elements. [Prompting Fundamentals]
- For people, describe scale, how much of the body shows, gaze and what the hands do. [Prompting Fundamentals]
- For edits, say "change only X" and list what to keep: identity, geometry, layout, labels. Repeat the keep list on every round. [Prompting Fundamentals]
- Put exact wording in quotes, say it appears once with nothing extra, and give font style, size, colour and position. Spell unusual names letter by letter. [Text in images; Marketing Creatives]
- Refer to input images by number and role, and say what moves where. [Multi-image inputs]
- Start with a clean base prompt and refine with single changes. [Iterate instead of overloading]
- Write ads as a creative brief: brand, audience, concept, composition and exact copy. [Ads Generation]
- Write slides, charts and diagrams as an artifact spec with the real numbers and labels, and rule out clutter. [Slides, Diagrams, Charts]
- Describe a UI mockup as a shipped product with real interface elements and avoid concept-art language. [UI Mockups]
- For educational visuals, give the audience, the lesson and every required label, and what to leave out. [Scientific / Educational Visuals]
- For comics, give one concrete action per panel. For recurring characters, set an anchor image and restate its features each time. [Story-to-Comic Strip; Children's Book Art]
- For transparency (gpt-image-2 only, in preview, and it also needs the API background setting), ask for an isolated subject and exclude scenery, backdrop, checkerboard and unwanted shadows. [Transparent backgrounds]

## Watch out
- OpenAI archived this page: it was removed from the active cookbook in December 2026 and survives only in the repository snapshot linked above. Treat it as advice for older models.
- Applies to OpenAI image models. Quality, size and background are API settings; the source does not test other image tools.
- A newer cookbook page uses gpt-image-2.6-sunburst, so model recommendations here are dated.
