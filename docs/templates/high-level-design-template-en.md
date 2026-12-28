# High-Level Design: \<system or capability>

> Write for readers who need to understand the design without reading code. File under `docs/designs/`. Leave interfaces, tasks and implementation details to the detailed design.
> See the [core design rules](../runbooks/core-engineering-design-rules-zh.md) and [writing guidelines](../runbooks/engineering-writing-guidelines-zh.md) (in Chinese). Remove instructions and examples before finalizing.

- **Date**: YYYY-MM-DD
- **Authors**: \<actual contributors, including AI tools>
- **Version**: v0.1
- **Status**: Draft / Reviewing / Locked
- **Audience**: \<who needs to make what decision>
- **Scope**: \<system version or design baseline; distinguish current behavior from the proposal>

## Revision History

| Version | Date | Authors | Summary |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | \<actual authors> | \<mechanism or decision covered in this version> |

## 1. Problem

\<Who runs into what problem, and under which conditions? Why does the current approach fall short? State the promised outcome and the behavior that must stay the same in one sentence.>

## 2. How It Works

\<Trace the request to its result. Which component makes the key decision? What state does it consult, who stores it, and how do other components learn the outcome?>

> If a diagram is clearer, show ownership boundaries and label arrows with what they carry. Add a one-sentence caption explaining the key relationship.

## 3. Walk Through One Scenario

> Example: A user times out after requesting an export and retries with the same request ID. Distinguish “job accepted” from “file ready.”

- Starting point: \<user action and existing state>
- Key decision: \<use the same component names as above; explain the check and state change>
- Observable result: \<what the user sees and how to confirm the promise holds>
- Exception: \<change one condition; describe the new outcome and recovery>

## 4. Trade-offs and Limits

\<Why choose this approach over the strongest alternative? State the cost, what the design cannot guarantee and what would cause the team to reconsider.>

**Further reading**: \<detailed design and section; for measured results, give the test conditions and link to the report>
