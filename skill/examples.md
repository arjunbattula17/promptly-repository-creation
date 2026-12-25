# Three examples

They show how much to change, not wording to copy.

1. [A vague request that is not code](#1-a-vague-request-that-is-not-code): the interview supplies almost everything.
2. [A bug in a repo](#2-a-bug-in-a-repo): the files answer most questions, and the checks fit the size of the fix.
3. [A good draft](#3-a-good-draft): almost nothing changes.

## 1. A vague request that is not code

**Before**

> can you go through these interviews and um tell me what people think

**What the interview settled:** the goal is to choose which one of three planned features to drop. The readers are two founders. The input is 14 transcripts in `interviews/`. "What people think" means views on the three features only. The user will check it by looking up five quotes. Asked about length, the user said "your call".

**After**

```text
Read the 14 customer interview transcripts in interviews/ and recommend which one of our three planned features to drop: shared calendars, offline mode or invoice templates.

Why: our two founders will make this choice next week. They have not read the transcripts and will rely on your summary.

What to deliver: one Markdown file, feature_views.md, of about one page (assumption). Start with the recommendation and the main reason. Then, for each feature, say how many of the 14 people raised it, what they said for and against it, and give two or three short quotes with the file name of each.

Limits:
- Cover views on these three features only. Leave out other complaints and requests.
- Count a person once per feature, however often they mention it.
- If a remark could mean two things, quote it under "Unclear" and do not count it.
- If the transcripts do not support a clear choice, say so and say what is missing.

Done when:
- Every quote appears word for word in the file named beside it.
- The counts for each feature match the people you list for it.
- The recommendation follows from the counts and quotes, and the strongest point against it is stated.
```

**Changes:** added the decision this serves, because it shows what to look for. Limited "what people think" to the three features, as you said. Added a rule for unclear remarks and a way to check quotes, because you plan to look some up.
**Guides used:** claude-blog-cowork-prompt-examples, anthropic-reduce-hallucinations
**Not confirmed:** the one-page length. You left it to me.

## 2. A bug in a repo

**Before**

> the export is broken when theres a comma in the customer name fix it

**What the files answered, so it was not asked:** the export is `write_rows` in `app/export.py`. It joins fields with commas by hand. Tests run with `pytest`, and `tests/test_export.py` has no case with a comma. **What was asked:** whether files that were already exported need repair. They do not.

**After**

```text
Fix the CSV export so that a customer name containing a comma stays in one column.

Context: write_rows in app/export.py joins the fields with commas and adds no quoting, so "Lee, Ana" becomes two columns and every later column moves. The import tool that reads these files follows standard CSV quoting.

Scope: change the export only. Files that were exported earlier stay as they are. The output for names with no special characters must not change.

Before you change code, read app/export.py and tests/test_export.py, tell me in two or three sentences what you plan to do, and wait for my go-ahead.

Done when:
- New tests in tests/test_export.py cover a name with a comma, a name with a double quote, a name with a line break, and a plain name whose output is the same as today. Each reads the file back with a CSV reader and compares the values. Show the first three failing before the fix and passing after it.
- pytest has no failures that were not there before the change.
- A fresh agent that did not write the fix has reviewed the change for bugs, and you have fixed the real ones or said why they are not real.
- You show me the actual output of the test runs.
```

**Changes:** named the function and the cause, which are in the repo. Added the double quote and the line break, because the same fault breaks them. Added tests that fail without the fix, a separate review and real output, so that "fixed" can be checked.
**Guides used:** claude-code-best-practices, vscode-bug-fix
**Not confirmed:** None

## 3. A good draft

**Before**

> Rewrite the attached onboarding email so that new customers book their setup call within a week of signing up. Readers are office managers with no IT background. Keep it under 150 words, keep the booking link exactly as it is, and do not mention pricing, because sales handles that. Give me one subject line and the body as plain text. It's done when it asks for one action only, the link is unchanged and the word count is under 150.

**After:** the same text, with "the attached onboarding email" changed to "the onboarding email below" and a marked place to paste it, because a fresh session has no attachment.

**Changes:** the draft was already complete, so I asked nothing. I changed only the pointer to the email.
**Guides used:** openai-chatgpt-everyday-prompting
**Not confirmed:** None
