# Quality assurance and user acceptance testing

## Implementation status

**User Acceptance Testing (UAT).** The app and the report were shared with the quality supervisors for testing, with written instructions and a tutorial. This is the latest documented stage. There is no documented evidence yet of production rollout or post-implementation results, and this repository makes no such claim.

## Quality assurance during the build

Because most of the technical build was executed by an AI agent, quality assurance focused on checking the agent's work against independent evidence rather than accepting it as delivered.

| Area | How it was checked |
|---|---|
| Historical migration | The original scores were recalculated from the migrated data and reconciled with the previous process (see [migration-and-validation.md](migration-and-validation.md)) |
| Report figures | Each report version came with a set of control figures calculated independently from the data, to confirm the model loaded and calculated correctly |
| Catalog cleanup | Ambiguous agent identifiers were flagged for human review instead of being merged automatically |
| Scoring rules | The effect of each rule change on historical scores was calculated and reviewed before it was adopted |
| Test records | Test evaluations created during development were identified and removed so they would not affect results |

## UAT approach

| Element | Description |
|---|---|
| Participants | Quality supervisors who will use the platform |
| Materials | Written instructions by email and a short tutorial of the app |
| Access | The app was shared with the participants, who were also given access to the report |
| Scope | Capturing service and payment evaluations, correcting evaluations, sending results to the vendor, maintaining agents and reading the report |
| Exit criteria | To be confirmed with the supervisors' feedback |

## Open items

- Collect and document the supervisors' UAT feedback.
- Confirm exit criteria and production rollout date.
- Measure results after rollout before claiming any improvement in quality.
