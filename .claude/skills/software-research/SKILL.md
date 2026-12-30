---
name: software-research
description: Research and rank improvement opportunities for a software product or codebase - UX, features, performance, reliability, maintainability - from evidence in the code, data, feedback and credible external sources, and deliver a ranked shortlist with the evidence, a scoped proposal and a measurable outcome for each. For informing a decision, not implementing it.
---

# Research and rank improvements

Research is only useful if it changes a decision. Start from that decision, gather evidence proportionate to it, and be explicit about what you know versus what you assume.

## 1. Frame it

Write down, and confirm with the requester if unclear:
- **The decision** this informs (for example "what to build next quarter for onboarding", "whether to replace the search engine").
- **The audience and outcome:** which users or which technical outcome (conversion, retention, latency, incident rate, developer speed).
- **Constraints:** budget, time, platforms, things that are off the table.
- **Depth:** a quick scan (an hour) or a deep study. Match the effort to the size of the decision.

## 2. Gather evidence

Use every source that exists, and note which ones didn't:

| Source | What it tells you |
|---|---|
| **The product and code** | how it actually behaves today; walk the flows yourself, read the code paths, note friction, dead ends, slow steps, error messages |
| **Usage data** | analytics funnels, drop-off points, feature adoption, search queries with no results |
| **Feedback** | support tickets, reviews, user interviews, sales and churn notes; count themes, don't cherry-pick quotes |
| **Operations** | incidents, error logs, slow queries, on-call pain, flaky tests, build times |
| **Code health** | hotspots (files changed most often and with the most defects), complexity, outdated dependencies, missing tests |
| **External** | competitors, standards, research papers, official docs; prefer primary sources and note the date |

Rules:
- **Cite everything:** file paths, dashboard names, ticket IDs, URLs with dates.
- **Separate facts from inferences** ("42% of new users drop at step 3" vs "probably because the form is long").
- **Look for disconfirming evidence** for your favourite idea.
- **Don't invent numbers.** If data is missing, say so and propose how to get it.

## 3. Generate and size opportunities

For each opportunity:
- **Problem:** who has it, how often, and the evidence.
- **Proposal:** the smallest change that would test the idea.
- **Impact:** expected effect on the outcome, with a range and the reasoning.
- **Effort:** rough size (S / M / L, or person-weeks) and main risks.
- **Confidence:** high (direct data), medium (indirect or partial evidence), low (assumption or analogy).

## 4. Rank

Score with **RICE** (Reach × Impact × Confidence ÷ Effort) or **ICE** (Impact × Confidence × Ease) and show the scores, but don't let the formula decide alone: call out dependencies, strategic fit and quick wins. Put low-confidence, high-impact ideas forward as **experiments**, not commitments.

## Report

Use [references/research-report-template.md](references/research-report-template.md). Keep it short: lead with the recommendation.

```
Decision: <what this informs>    Recommendation: <top 1–3, in one paragraph>

| Rank | Opportunity | Evidence | Impact | Effort | Confidence | Score |
|---|---|---|---|---|---|---|

For each of the top 3: problem, evidence, proposal, how to measure success (metric, baseline, target), risks.
Evidence gaps: <what data was missing and how to get it>
Not recommended: <ideas considered and why they lost>
```

## Done when

- Every claim in the ranking has a citation or is marked as an assumption.
- Each top recommendation has a measurable success metric with a baseline.
- The requester could make the decision from this report without asking for more.
