<!-- Template history (remove when drafting). Document versions start separately at v0.1.
Unnumbered baseline (backfilled): a048264, 2026-12-27.
v0.1 | 2027-01-01 | 聂愿愿 / Codex | Draft | Revisions and rounds
-->

# Design Assessment: \<proposal>

> Assess whether to adopt an existing proposal. File under `docs/reviews/`. Use an [adversarial review](../templates/adversarial-review-template-en.md) separately to explore failures from multiple perspectives.
> See the [core design rules](../runbooks/core-engineering-design-rules-zh.md) and [writing guidelines](../runbooks/engineering-writing-guidelines-zh.md) (in Chinese). Remove instructions before finalizing.

- **Date**: YYYY-MM-DD
- **Authors**: \<actual contributors, including AI tools>
- **Version**: v0.1
- **Status**: Draft / Reviewing / Locked
- **Design assessed**: \<title, original authors, link and revision; give the access date if the revision is unknown>
- **Scope**: Round 1; \<focus, exclusions and checks performed>

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | \<scope and conclusion for this round> |

## 1. Recommendation

**Recommendation**: Adopt / Adopt with changes / Defer / Insufficient evidence.

\<Summarize decisive evidence, strengths to keep and blocker IDs. Say explicitly if none were found. This recommendation is neither formal approval nor verification of an implementation.>

## 2. Understanding the Design

\<Restate the goal, constraints and key mechanism. Cite the relevant sections and distinguish confirmed facts from inferences and unverified assumptions.>

## 3. Key Findings

> Order by impact and keep IDs stable across rounds. When the design is silent, ask for clarification instead of inferring a defect in the implementation.

### D1: \<specific impact>

- Type: \<blocker / suggestion / clarification>
- Evidence: \<section and short quote or labeled paraphrase; supporting evidence>
- Impact: \<trigger, affected goal and consequence>
- Recommendation: \<smallest change or question to resolve; what to preserve and at what cost>

## 4. Required Checks and Follow-up

| ID | Assumption to test | Method and decision criterion | Evidence or next step |
|---|---|---|---|
| D1 | \<assumption> | \<what result would change the recommendation> | \<evidence or owner> |

**Pending decisions**: \<only questions that affect the choice of design; write “None” if settled>

## 5. Feedback for the Author (Optional)

Keep one report per design. Start a round only on explicit reviewer request or when a response, revision or new evidence after publication requires substantive review. Research, draft edits, partial sends and receipts only revise the document.

Track round, design revision, issue ID and Draft / Final unsent / Sent unconfirmed / Publication confirmed. Preserve final and posted wording; pause if stale. Check the thread for missing receipts rather than sending twice. Recording does not authorize publication.

- Round 1 · D1 · Unsent: \<self-contained feedback with the source section and a specific question>
- If sent: \<retain the exact final wording, date and discussion link; record the author’s reply>
- Reassessment: \<new revision, changes since the previous round and evidence; a reply or closed discussion alone does not establish resolution>
