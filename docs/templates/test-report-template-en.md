# Test Report: \<suite / case>

> Save actual results in `docs/test-reports/`. If a separate plan exists, link the report from it. See the [test plan template](../templates/test-execution-plan-template-en.md).

- **Date**: YYYY-MM-DD
- **Authors**: \<actual human and AI contributors>
- **Version**: v0.1
- **Document status**: Draft / Reviewing / Locked
- **Result**: PASS / FAIL / FLAKY / BLOCKED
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

## 2. Run History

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
