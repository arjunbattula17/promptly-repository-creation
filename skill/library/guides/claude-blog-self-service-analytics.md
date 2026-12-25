---
title: "How Anthropic enables self-service data analytics with Claude"
url: https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude
fetch_url: https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude
publisher: "Anthropic"
published: "2026-06-03"
read: 2026-12-25
scope: general
license: "All rights reserved / not stated"
group: "Research, analysis and writing"
when: "Pin down metrics, sources and time windows in data analysis, SQL and dashboard drafts"
---
# How Anthropic enables self-service data analytics with Claude

**Use when:** data analysis drafts: metrics, SQL, dashboards or any question answered from a warehouse or spreadsheet set.

## Rules
- Pin down each metric before any query: what action counts, who is excluded, which time window. Unclear terms were one of the three main causes of wrong answers. [Data is not software]
- Name the trusted source for each number, and say what to use if it does not cover the question. [Sources of truth]
- Define time words. Their own convention is that "last week" means the last complete calendar week, not the past 7 days, with a stated time zone. [Appendix]
- Give the business reason for the question, so Claude answers what was meant and not only what was typed. [Business context]
- List the known traps: required filters, fields that look right but are not, tables that lag. [Skills: reference docs]
- Name decisions that belong to someone else, and ask for the data only on those. [Appendix]
- Ask for the result to state its source, the filters and exclusions used, how fresh the data is, and which parts are observation and which interpretation. [Online validation; Appendix]
- Ask for an adversarial pass over the assumptions behind important answers. [Online validation]
- Ask for a basic check that the data is current, complete and free of odd values. [Online validation]
- Do not just point to a pile of old queries. Claude could not match a new question to the right one. What worked was distilling them into short reference notes and reusable analysis patterns. [Sources of truth; Ablation techniques]

## Watch out
- Measured on Anthropic's own evals: accuracy did not exceed 21% without skills and was above 95% with them. The adversarial review added 6% accuracy for 32% more tokens and 72% more time. Access to thousands of old queries moved accuracy by less than a point.
- Plausible but wrong answers remain the unsolved failure. Anything for leadership gets human sign-off.
- Most of the article is about building data infrastructure, left out here.
