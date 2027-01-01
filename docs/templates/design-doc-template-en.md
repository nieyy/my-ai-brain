<!-- Template history (remove when drafting). Document versions start separately at v0.1.
Unnumbered baseline (backfilled): a048264, 2026-12-27.
v0.1 | 2027-01-01 | 聂愿愿 / Codex | Draft | Behavior contracts, phase exits and acceptance tiers
-->

# Design: 〈topic〉

- **Date**: YYYY-MM-DD
- **Version**: v0.1 · **Authors / owner**: 〈contributors and owner〉
- **Baseline and evidence**: 〈full commit, earlier checks and limits〉
- **Verification report**: 〈same-task link or planned path〉
- **Status**: Draft / Reviewing / Locked
- **Source project / branch**:
- **Related research / code walkthrough / review**:

## Revision History

| Version | Date | Author | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | 〈author〉 | Initial draft. |

## 1. Summary

- What problem this design solves:
- Chosen direction:
- Expected outcome:
- What an AI Agent should be able to implement from this document:

## 2. Context and Goals

- Current state:
- Pain points / motivation:
- Goals:
- Non-goals:
- Constraints:
- Success criteria:

## 3. Current System Alignment

| Area / module | Current behavior | Design impact |
|---|---|---|
|  |  |  |

## 4. Candidate Options

Compare only meaningful alternatives. Could the existing behavior, reuse or removal of a mechanism meet the same contract?

| Option | Change and cost | Distinguishing scenario |
|---|---|---|
| 〈option〉 | 〈expected benefit, evidence and risks〉 | 〈observable difference〉 |

## 5. Decision

- Choice and rationale: 〈why this option and what would change the decision〉
- Behavior contract: 〈guarantees on success, effects possible after errors or timeouts, compatibility and forbidden side effects〉

## 6. Detailed Design

### 6.1 Architecture / Flow

```text
[component / caller]
  -> [new or changed module]
  -> [state / storage / external system]
```

### 6.2 Data / State Model

- New or changed fields:
- Ownership / lifecycle:
- Migration / backfill:
- Compatibility:

### 6.3 API / CLI / Interface Changes

- Public interface:
- Internal interface:
- Input validation:
- Output / error shape:

### 6.4 Key Flows

| Flow | Entry point | Steps | Result |
|---|---|---|---|
|  |  |  |  |

### 6.5 Error Handling and Edge Cases

- Expected errors:
- Retry / timeout behavior:
- Partial failure behavior:
- Concurrency / ordering:
- Idempotency:

### 6.6 Observability and Operations

- Logs:
- Metrics:
- Alerts:
- Debug commands / queries:
- Rollback / disable switch:

## 7. Implementation and Verification Plan

Shared constraints: 〈environment, prohibited actions, evidence〉. Repeat phases as needed. Continue within authorization when exit and next entry criteria hold; pause affected work on stop conditions. Locked means neither authorized nor passed.

### Phase 1: 〈deliverable〉

- Scope: 〈prerequisites, modules, migrations and compatibility〉
- Verification: 〈runnable commands or steps, expectations and acceptance IDs〉
- Exit: 〈usable path, evidence required and next entry conditions〉

### Overall Acceptance

Derive expectations from the contract. Which incorrect implementation could still pass? For example, a deduplicated list can hide double billing; check actual charges after a retry.

| ID / input and timing | Action and path evidence | Expected outcome and failure criterion | Requirement and trigger evidence |
|---|---|---|---|
| A1 · 〈scenario〉 | 〈commands, fixtures or manual steps〉 | 〈observable result, threshold or forbidden effect〉 | Required / Conditional / Observation only |

Required and triggered checks must pass. Unknown triggers remain open. Skipped, deferred or unsupported checks are not passes. Observations neither substitute for required checks nor block acceptance alone. Record results in the linked report.

### External Dependencies and Follow-up (if applicable)

〈Blocked step and how to verify resolution; separately list post-delivery actions, timing and checks.〉

## 8. Rollout and Rollback

- Rollout sequence:
- Feature flag / config gate:
- Deployment order:
- Monitoring during rollout:
- Rollback steps:
- Data cleanup if rollback happens:

## 9. Risks and Mitigations

| Risk | Impact | Mitigation | Test / signal |
|---|---|---|---|
|  |  |  |  |

## 10. AI Agent Handoff Checklist

- [ ] Compare the actual revision to the baseline and check where earlier evidence still applies.
- [ ] 〈Task-specific pitfalls, stop conditions and decisions requiring approval〉

## 11. Open Questions

Pending decisions: 〈question and blocked phase; do not finalize a blocked design〉. Assumptions: 〈check ID and action if disproved〉.
