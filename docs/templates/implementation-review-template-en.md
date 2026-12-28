# Independent Implementation Review: \<project and task>

> Check code and existing evidence against agreed criteria. File under `docs/reviews/`. A review does not authorize changing code, running more tests or posting comments.
> See the [core design rules](../runbooks/core-engineering-design-rules-zh.md). Use the [writing guidelines](../runbooks/engineering-writing-guidelines-zh.md) for peer feedback (both in Chinese). Remove instructions before finalizing.

- **Date**: YYYY-MM-DD
- **Authors**: \<actual contributors, including AI tools>
- **Version**: v0.1
- **Status**: Draft / Reviewing / Locked
- **Task basis**: \<link and revision of the requirements, design, fix proposal or retrospective; agreed changes>
- **Current round**: Round 1; \<current stage and proposed next step>

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | \<scope and conclusion> |

## 1. Review Conclusion

**Recommendation**: Proceed / Reassess after fixes / Await essential evidence.

\<List blocker IDs, why each matters now and the minimum needed to clear it. Write “None” if clear. Distinguish readiness for validation, merge and release. Do not block the current stage on later checks.>

## 2. Baseline and Scope

- Reviewed: \<repository, base and head commits or an identifiable candidate snapshot; note any uncommitted changes included>
- Tested: \<report, actual build, environment and differences from the reviewed snapshot>
- Coverage: \<paths inspected, exclusions and implications>

## 3. Acceptance Evidence

> Keep the agreed IDs and criteria. Identify the assertion that would catch a fault; test names and pass counts alone are insufficient. Untested does not mean passed, and missing evidence does not prove a defect.

| ID and criterion | Implementation location and behavior | Assertion, observation and evidence link | Judgment and limits |
|---|---|---|---|
| A1 · \<observable outcome> | \<file, function or commit> | \<what should make the test fail; actual result> | \<met / unmet / untested / inconclusive> |

## 4. Findings and Recommendations

### R1: \<specific impact on users or the system>

- Reference: \<criterion ID and code location>; \<defect / verification gap / optional suggestion>; \<blocks this stage or not>
- Evidence: \<trigger, actual behavior and deviation from expectations; separate observation from inference>
- Closure: \<smallest correction or missing evidence and how to confirm resolution>

## 5. Review History and Remaining Limits

> Append one row per round, preserving original findings and decisions. Recheck changes and their effects. Distinguish “changed, awaiting verification” from “verified.” Close the stage once criteria are met and no blockers remain.

| Round and date | Snapshot and changes | Finding IDs, status and new evidence | Decision and limits this round |
|---|---|---|---|
| 1 · YYYY-MM-DD | \<baseline revision> | \<R1 or none> | \<decision and exclusions> |

## 6. Remaining Work

\<Hand off only open IDs, the next action, how to check it and what evidence to return. If only an external decision remains, say who must confirm what. Write “None” if done.>
