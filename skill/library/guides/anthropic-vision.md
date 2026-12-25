---
title: "Vision"
url: https://platform.claude.com/docs/en/build-with-claude/vision
fetch_url: https://platform.claude.com/docs/en/build-with-claude/vision.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Documents, images and data"
when: "Writing prompts that include screenshots, photos, charts or scanned pages"
---
# Vision

**Use when:** Writing prompts that include screenshots, photos, charts or scanned pages.

## Rules
- Put images before the text that asks about them. Other orders still work, but this one is preferred. [Send images to Claude]
- Label several images (Image 1, Image 2) and refer to them by label. [Multiple images]
- Use clear, upright images with readable text. Crop or resize large ones yourself, but do not crop away needed context. [Image quality guidance]
- Treat counts and positions as approximate, and ask for a check where they matter. [Limitations]
- Do not ask Claude to name people in images; it refuses. [Limitations]
- Do not ask whether an image is AI-generated; it cannot tell. [Limitations]
- Give date, place or other metadata in text, because Claude does not receive image metadata. [FAQ]
- Do not ask Claude to generate or edit an image. The page says it only understands images. [FAQ]

## Watch out
- Mistakes are more likely on low-quality or rotated images and on images under 200 pixels.
- Claude is not designed to read complex scans such as CT or MRI.
- Only the first frame of an animation is used.
- Claude 4.7 and later handle up to 2,576 pixels on the long edge; other models 1,568. Larger images are scaled down, which can make small text unreadable.
- The computer use page gives the opposite order for click tasks: instruction first, then the screenshot.
