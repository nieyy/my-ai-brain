# Engineering practice: \<method and problem it solves>

- Date: YYYY-MM-DD
- Authors: \<actual contributors>
- Status: Draft / Reviewing / Locked
- Current version: v0.1
- Basis: \<project and applicable versions, designs, test reports or retrospectives>

## Revision history

| Version | Date | Author | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<author> | Initial scope: \<where this applies> |

## 1. Overview

\<Who can use this practice, under what conditions, and to what effect? Which limitation should they know before trying it?>

## 2. Background and problem

\<Describe a specific failure of the previous approach and who it affected. State the goal, behavior to preserve, cost limits and non-goals.>

## 3. Approach

- Prerequisites: \<inputs, dependency versions, necessary permissions and a recoverable starting point>
- Decision: \<why this works, a viable alternative, the trade-off and when the choice would change>

| Step and owner | Action and inputs | Expected output | When to stop and how to recover |
|---|---|---|---|
| \<step> | \<reproducible action> | \<criterion> | \<warning sign, cleanup or rollback, retry conditions> |

## 4. Results and lessons

\<Specify the workload, sample size, time window, units and controls. Without a comparable baseline, report observations and uncertainty rather than estimating gains.>

| Metric or behavior | Previous approach | New approach | Evidence, confounders and interpretation |
|---|---|---|---|
| \<definition> | \<baseline> | \<measurement> | \<report or run ID and what it demonstrates> |

\<Walk through an actual attempt: symptom, decision, outcome and cause. Include failures or counterexamples. Distinguish possible explanations from confirmed causes.>

## 5. Reuse and follow-up

- Adoption: \<smallest trial, settings to adapt, signs to proceed or stop>
- Maintenance: \<known limits, conditions that call for revalidation, owner or open questions>
