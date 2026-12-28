# Delivery retrospective: \<task and key behavior>

- Date: YYYY-MM-DD
- Authors: \<actual contributors>
- Status: Draft / Reviewing / Locked
- Current version: v0.1

**Conclusion**: \<How much of the original problem did we solve? Identify the decisive evidence and one thing to keep or change next time.>

## Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<author> | First retrospective: \<delivery scope> |

## 1. Evidence and baselines

- At kickoff: \<requirements, design revision, acceptance criteria and known limits>. Date later requirements separately.
- At delivery: \<source repository, starting and final commits, shipped build and test report>. Identify any difference between the tested and delivered builds.
- Gaps: \<what cannot be verified and why it matters>. Use existing evidence by default; propose additional tests separately.

## 2. Did the design solve the original problem?

\<Choose one decision. What could we know at the time? If implemented exactly as designed, which user scenario might still fail? What check would catch that failure while allowing other correct implementations? Separate later discoveries from omissions at kickoff.>

## 3. Did the implementation deliver what was promised?

| Promise and reference | Implementation and deviation | Observation and evidence | Finding and limits |
|---|---|---|---|
| \<observable behavior> | \<commit, file or function> | \<run ID and result> | \<verified / unmet / untested / blocked / inconclusive, with reason> |

\<Explain rework or missing outcomes. A reverted experiment cannot validate the final build. An unavailable environment alone does not prove a defect.>

## 4. One lesson for the next design

- Condition and question: \<During which operation or state should a designer ask what?>
- Evidence and exceptions: \<cite the decisive evidence above; explain when it does not generalize>.
- Action: \<keep the criterion, improve execution, propose a change to a shared principle, or record that no lesson generalizes>.
