---
title: "Large Language Models Can Follow Instructions, But Not Many at Once: Phase Transitions in Compositional Constraint Satisfaction"
url: https://arxiv.org/abs/2608.12426
fetch_url: https://arxiv.org/html/2608.12426
publisher: "Mariya I. Vasileva (work done at Meta Superintelligence Labs)"
published: "12 Aug 2026"
read: 2026-12-25
scope: general
license: "CC-BY-4.0"
group: "Defining and checking \"done\""
when: "Decide how many hard limits one output can carry, and which of them need a check afterwards"
---
# Large Language Models Can Follow Instructions, But Not Many at Once: Phase Transitions in Compositional Constraint Satisfaction

**Use when:** Decide how many hard limits one output can carry, and which of them need a check afterwards.

## Rules
- Keep the rules that must all hold in one piece of text to about five. At seven, even the strongest model met all of them less than half the time, and 12 of 15 models fell below half at three or fewer. [Abstract, 4]
- Drop exact counts unless the user needs them. Exact numbers of words, characters, lines or paragraphs, and fixed orderings of sentences, failed soonest as rules were added. [4, Table 2]
- Prefer yes-or-no rules, such as a word that must or must not appear, or a named structure. These held up best. [4, Table 2]
- Avoid several rules that hang on the same feature, such as a sentence count and a rule about each sentence. One wrong count breaks them all. [4]
- Check countable limits with a script or command after writing, and check each as pass or fail. A near miss looks fine to a reader but is still a miss. (The script is an inference; the paper calls for strict pass-or-fail checks.) [6]
- After the text is written, send a second request to check it against the rules and correct it. This bought about one more rule. Asking for a plan first bought nothing. [5, Table 3]
- Do not count on picking or reordering rules to fix an overloaded prompt. Failures were nearly independent and order made almost no difference. [4]

## Watch out
- 15 models, 2026, including Claude Opus 4.7, Opus 4.6, Sonnet 4.5 and GPT-5.5. Claude Opus 4.7 met all rules more than half the time up to five rules, GPT-5.5 up to six. Claude Opus 5.6 is newer and was not tested.
- The rules were strict puzzles for short essays, such as avoiding a letter. Ordinary requirements on content, tone or behaviour were left out. Our reading, not the paper's: this is not a cap on the number of requirements in a spec. The author does say that five to six limits is within the range of real use. [Limitations]
- Sets of rules that could not all be met were removed first, so the finding that rules do not interfere says nothing about contradictions in a real draft. [3.2]
- The correction pass was tested on three models only, and Claude Opus 4.7 showed no average gain from it. [5, Table 3]
