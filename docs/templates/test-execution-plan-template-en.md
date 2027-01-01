<!-- Template history (remove when drafting). Document versions start separately at v0.1.
Unnumbered baseline (backfilled): a048264, 2026-12-27.
v0.1 | 2027-01-01 | 聂愿愿 / Codex | Draft | Execution state, budget and recovery
-->

# Test Execution Plan: \<topic>

- **Date**: YYYY-MM-DD
- **Authors**: \<actual human and AI contributors>
- **Version**: v0.1
- **Plan status**: Draft / Ready / Superseded (readiness, not a test result)
- **Execution**: Not started / Running / Blocked / Stopped early / Completed; outstanding IDs and reasons:
- **Budget**: 〈start, deadline with time zone, treatment of waiting, retry or resource limits; no reset on resume〉
- **Basis**: \<requirement, design, or RCA and version; list reusable historical evidence>
- **Linked report**: \<required; use a relative link to an existing report or a complete file path under docs/test-reports/ for a new one>

> Save the plan in `docs/test-plans/`. Reuse the report for this task and purpose if one exists. Keep historical references separate. Small tasks may use the design's verification steps directly.

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | Initial plan. |

## 1. Objectives and Scope

- Behavior or hypothesis and basis for expectations:
- Coverage, exclusions, and remaining risks:
- Authorization: \<distinguish testing, evidence collection, code changes, commits, and pushes; testing alone does not authorize fixes>
- Order and cost: \<prioritize by risk and dependencies; estimate build time, execution, and necessary repetitions>

## 2. Environment and Entry Checks

| Item | Expected conditions and checks |
|---|---|
| Source and runtime | \<branch, commit, local changes, dependencies, build steps, and checks of actual artifact provenance> |
| Access and resources | \<permitted environment, roles, settings, capacity, and isolation> |
| Cases and tools | \<selectors, expected discovery count, disabled cases, and working probes> |
| Evidence | \<unique Run ID and local evidence directory per attempt; preserve existing records> |

**Entry criteria**: \<which failed checks must stop execution, and how to establish readiness?>

## 3. Cases and Criteria

| ID / priority | Objective and basis | Scenario and inputs | Assertions and proof the target path ran | Dependencies / estimate |
|---|---|---|---|---|
| T01 / \<priority> | \<behavior and contract> | \<natural reproduction, injected fault, or constructed state; controlled conditions> | \<observable state, thresholds, and failure conditions> | \<prerequisite or independent; duration> |

- Planned counts: \<by case and configuration; identify applicable prior evidence and changes requiring retesting>
- Causal criteria, if relevant: \<which results support, refute, or leave the hypothesis open? Add distinguishing steps only when they affect the judgment>

- Reuse design IDs and Required / Conditional / Observation only tiers. Specify a plausible false pass, path signal and assertion that would catch it. Unknown triggers remain open.
- Performance comparisons (if relevant): predefine baseline, timing window, sample validity, noise, aggregation, regression limits and inconclusive outcomes. Set retry limits and whether to repeat one arm or both after invalid collection. Keep valid slow samples and regressions.

## 4. Execution Steps

Immediately checkpoint long jobs in report §2 and update execution status.

### T01: \<behavior>

1. \<Working directory, initial data, preflight checks, and signals that dependencies are ready>
2. \<Runnable commands, versioned scripts with arguments, or manual steps; identify any injection point and how to verify it fired>
3. \<Observable completion condition, timeout, and rationale; record start/end times, runtime build, original exit code, and assertion output>
4. \<How to restore settings, undo injections, preserve evidence, and clean up task-owned resources on success or failure>

> Keep IDs stable across cases and steps. Run cases concurrently only when independent and isolated. After an interruption, check what already took effect before repeating any destructive operation.

## 5. Failure and Continuation Rules

- Resume from report §2. Verify job identity, logs and remaining budget. Monitor running jobs, collect completed results and never restart or clean up unknown jobs. Continue only ready, unfinished steps.
- Proceed within authorization without pausing for checkpoints. At a limit or stop condition, stop dispatching affected work, preserve evidence and report. Confirm budget or scope changes first.
- Update the report before handing off, then refresh execution status and pending items without changing plan readiness. Acceptance requires all required and triggered checks to pass.

- Separate environment, runner, case, and product failures. Leave the cause open if evidence is insufficient.
- Identify stop conditions, blocked cases, and dependencies. Continue only safe, independent work.
- Justify retries, state counts, and retain the first failure. Never skip assertions, change baselines, or relax timeouts to force a pass.
- Confirm changes to acceptance criteria first, retain original results, and update the plan version. Fix and retest only within scope.

## 6. Exit Criteria and Deliverables

- [ ] \<List mandatory cases and thresholds>. Account for skipped, blocked, unexecuted, and explicitly waived items; none count as passes.
- [ ] Use the [test report template](../templates/test-report-template-en.md) even for failed or blocked runs. Include the plan version and case IDs. Count retries separately.
- [ ] Once the report exists, link both documents using relative paths. Keep results out of the plan. Record evidence, remaining risks, and resource recovery in the report.
