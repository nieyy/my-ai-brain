<!-- Template history (remove when drafting). Document versions start separately at v0.1.
Unnumbered baseline (backfilled): a048264, 2026-12-27.
v0.1 | 2027-01-01 | 聂愿愿 / Codex | Draft | Separate diagnosis and repair
-->

# RCA: \<observable symptom>

> Save in `docs/rca/`. Cite the relevant run rather than copying the full log. See the [test report template](../templates/test-report-template-en.md).

- **Date**: YYYY-MM-DD
- **Authors**: \<actual human and AI contributors>
- **Version**: v0.1
- **Document status**: Draft / Reviewing / Locked
- **Component / module**: \<affected area>
- **Diagnosis**: Investigating / Confirmed / Original hypothesis ruled out / Inconclusive
- **Repair**: Not implemented / Mitigated / Changed but unverified / Verified fix / No fix needed

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | Initial RCA. |

## 1. Symptoms

- What users, tests, or the system observed: \<time, behavior, minimal redacted error or assertion>
- Expected behavior and basis: \<requirement, interface, or test contract>
- Did the behavior violate that contract? \<distinguish a product defect, protective rejection, and an incorrect expectation>

## 2. Impact

- Scope and duration:
- Data integrity risk and evidence:
- Automatic recovery, conditions for recovery, and current blockers:

## 3. Minimal Context

- Analysis baseline: \<source revision and relevant uncommitted changes>
- Runtime identity: \<when citing runs, include artifact provenance, configuration, inputs, and Run ID; distinguish natural events, injected faults, and constructed states>
- Key call chain or state flow: \<entry → state change → visible outcome>

> A source revision does not prove which build ran. Mark unknowns; do not rerun solely to fill fields.

## 4. Root Cause Analysis

### Trigger

\<What action, state, or timing directly triggered the issue?>

### Root Cause

\<Trigger → incorrect state or wait → observed symptom. Connect each step to measurements or code locations, distinguishing observations, deductions, and open questions. The error location alone does not establish the cause.>

### Contributing Factors

\<Which conditions amplified the impact? Which alternative explanations remain open?>

### Why not caught earlier

\<Why did existing tests, monitoring, or reviews miss the issue?>

For each alternative state predictions, counterevidence and missing checks. Failure to reproduce is not disproof. Revise the diagnosis on contrary evidence, preserving prior findings and reasons.

## 5. Fix

Identify paths sharing the failure mechanism and justify inclusion or exclusion. In section 6 separately verify the original trigger, related paths and safeguards; note gaps.

- Mitigation: \<applied or proposed, effect, and conditions for reversal>
- Permanent fix: \<which causal link each change removes; required safeguards and compatibility>
- Implementation status: \<distinguish proposed, implemented, deployed, and verified changes; cite evidence>

## 6. Verification

| Question | Criteria | Commands or steps and run records | Results and limits |
|---|---|---|---|
| Is the cause established? | \<observation that distinguishes competing causes> | \<existing evidence or planned steps> | \<supports / refutes / inconclusive, and why> |
| Does the fix work? | \<assertions under the original trigger and behavior that must not change> | \<relative report link, case ID / Run ID> | \<observations or reason not run> |

> Reproduction alone does not prove the cause; a confirmed cause does not verify the fix. Reuse relevant evidence and propose only the smallest checks needed to close material gaps.

## 7. Follow-up

- [ ] \<preventive action / owner / completion criteria and verification date>
- Unrelated risks already found: \<track separately without expanding this fix>
