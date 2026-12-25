---
title: "PDF support"
url: https://platform.claude.com/docs/en/build-with-claude/pdf-support
fetch_url: https://platform.claude.com/docs/en/build-with-claude/pdf-support.md
publisher: "Anthropic"
published: "not shown"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Documents, images and data"
when: "Writing prompts that ask questions about, or extract data from, a PDF"
---
# PDF support

**Use when:** Writing prompts that ask questions about, or extract data from, a PDF.

## Rules
- Refer to pages by the number the PDF viewer shows, not the number printed on the page. [Improve performance]
- Put the PDF before the question. [Improve performance]
- Ask about charts, tables and diagrams directly. Claude receives each page as an image as well as text. [How PDF support works]
- Split a large or dense PDF into sections and ask about one at a time. [Check PDF requirements; Improve performance]
- Use a PDF with upright pages, readable text and no password. [Check PDF requirements; Improve performance]

## Watch out
- Dense pages can fill the context window before the page limit is reached. The page estimates 1,500 to 3,000 text tokens per page, plus the page image.
- This describes PDFs sent through the API. The page does not say how Claude Code reads PDFs.
- The limits listed for images also apply to PDFs.
