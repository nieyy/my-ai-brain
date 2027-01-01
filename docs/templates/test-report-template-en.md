<!-- Template history (remove when drafting). Document versions start separately at v0.1.
Unnumbered baseline (backfilled): a048264, 2026-12-27.
v0.1 | 2027-01-01 | 聂愿愿 / Codex | Draft | Run checkpoints and acceptance tiers
-->

# Test Report: \<suite / case>

> Save actual results in `docs/test-reports/`. If a separate plan exists, link the report from it. See the [test plan template](../templates/test-execution-plan-template-en.md).

- **Date**: YYYY-MM-DD
- **Authors**: \<actual human and AI contributors>
- **Version**: v0.1
- **Document status**: Draft / Reviewing / Locked
- **Result**: Pending / PASS / FAIL / FLAKY / BLOCKED
- **Basis**: \<relative link to the plan, version executed, and case IDs; if no separate plan exists, cite the design's acceptance criteria>
- **Branch / Commit**: \<source baseline and relevant uncommitted changes>
- **Runtime identity**: \<build ID, artifact checksum or runtime version and how it was checked; mark unknowns, as a source revision alone is insufficient>
- **Environment and inputs**: \<relevant resource limits, data size, concurrency, duration, and settings>
- **Command**: \<working directory, actual commands and arguments or reproducible manual steps; redact sensitive values>

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | Initial report. |

## 1. Summary

- Question, expected behavior, and basis:
- Coverage: \<counts for planned, executed, passed, failed, skipped, blocked, and not run; list retries separately>
- Case outcomes, occurrence of the target symptom, and evidence for the proposed cause: \<answer separately>
- What blocks progress and which required checks remain:
- Cleanup: \<settings restored, resources released, and outstanding actions>

List requirement, trigger evidence and outcome by acceptance ID. PASS requires all required and triggered checks to pass. Unknown triggers, missing evidence and skips are not passes. Separate observations.

## 2. Run History

### Current checkpoint (long jobs)

Record one row per concurrent job at launch. Refresh on state change, interruption or handoff. Append history below; never overwrite first failures. Use verifiable redacted identifiers, not credentials.

| Plan version / phase / case ID | Run ID / job identity and start | Checked at with zone / state | Logs and results | Completed / blocked | Deadline and remaining budget / next action |
|---|---|---|---|---|---|
| 〈version, phase, T01〉 | 〈run, job ID or process and start time〉 | 〈time and evidence〉 | 〈exit code and assertions〉 | 〈last completed step〉 | 〈no reset on resume〉 |

Verify identity and logs on resume. Monitor running jobs, collect finished results and never restart or clean up unknown jobs. Update execution status without changing plan readiness.

### Run details

> Record each attempt separately. Retain the first failure and note changes in build, inputs, or environment. If a human intervention changed the run, record when, why, and the outcome. Document revisions are not runs.

| Time / Run ID | Case ID / runtime build | Hypothesis and changes | Assertions, measurements, and result | Conclusions and limits | Evidence |
|---|---|---|---|---|---|
| \<time / R01> | \<T01 / build> | \<baseline or change> | \<expected vs. actual, exit code> | \<what this demonstrates> | \<locator> |

## 3. Failure Details

> Write “None” if there were no failures. If blocked, identify the unmet prerequisite.

- Affected case IDs / Run IDs:
- Error signature or failed assertion: \<shortest relevant redacted excerpt>
- Difference between the first failure and retries:

## 4. Analysis

> Give evidence even for PASS. Failure to reproduce does not prove absence; matching errors do not establish a shared cause.

- Observations: \<measurements or assertions showing that the target path ran>
- Deductions: \<evidence for or against the hypothesis; distinguish source analysis and simulations>
- Untested items and limits of the conclusion:
- Next step and whether RCA is needed: \<retain agreed checks; name any further evidence that could change the judgment>

## 5. Evidence

- Run records, full logs, and configuration snapshots by Run ID: \<keep raw records in local `logs/`; include only redacted summaries and locators here>
- Related patches, RCA, and follow-up verification: \<link existing documents relatively; mark work not yet done>
