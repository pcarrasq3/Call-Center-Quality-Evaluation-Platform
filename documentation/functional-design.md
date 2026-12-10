# Functional design

This document describes how the app works from the supervisor's point of view. Screen names are descriptive and may differ from the production app.

## Users and roles

| Role | What they do |
|---|---|
| Quality supervisor | Evaluates calls, corrects their own recent evaluations, sends results to the vendor, maintains the agent catalog and uses the Power BI report |
| Authorized business user | Maintains criteria and call reasons directly in the SharePoint lists, without changing the app |

## Screens

### 1. New evaluation

| Element | Behavior |
|---|---|
| Call type | Service or Payment. Changing it loads the criteria set for that type |
| Vendor and agent | The agent is selected from the active agent catalog |
| Call reason | Selected from the closed catalog of call reasons |
| Follow-up indicator | Marks whether the evaluation is a re-evaluation after coaching |
| Criteria | One row per active criterion of the selected type, grouped by error category, with the allowed answers for each criterion |
| Live score | Recalculated every time an answer changes |
| Error flags | One indicator per error category; failures in critical criteria are highlighted immediately |
| Comments | Free text for the supervisor's notes |
| Save | Enabled only when every criterion has an explicit answer and every required "not applicable" reason is filled in |

The evaluator is not selected on screen. It is captured from the signed-in account when the record is saved (FR-03).

### 2. My evaluations

| Element | Behavior |
|---|---|
| List | The supervisor's own evaluations, most recent first |
| Correct | Opens a recent evaluation for correction within a configurable period |
| Send to vendor | Sends the result of an evaluation to the vendor by email |
| Follow-up status | Shows where the evaluation stands in the follow-up cycle |

### 3. Agents (administration)

| Element | Behavior |
|---|---|
| Add agent | Creates a new agent with vendor and active status |
| Deactivate agent | Removes the agent from the selection lists without deleting their history |

## Evaluation flow

```mermaid
flowchart TD
    A[Select call type] --> B[Load active criteria for that type]
    B --> C[Select agent, vendor and call reason]
    C --> D[Answer every criterion]
    D --> E{All answers explicit<br/>and reasons complete?}
    E -- No --> D
    E -- Yes --> F[Save evaluation<br/>score and four error flags]
    F --> G{Any error?}
    G -- No --> H[Done]
    G -- Yes --> I[Send result to vendor]
    I --> J[Follow-up: notified,<br/>coaching given, re-evaluation]
```

## Business rules

| ID | Rule |
|---|---|
| BR-01 | Only active agents, call reasons and criteria are offered in the app |
| BR-02 | Every criterion needs an explicit answer; a blank is never interpreted as "not applicable" |
| BR-03 | "Not applicable" is available only for criteria that allow it; some criteria require a reason |
| BR-04 | "Not applicable" answers are excluded from the score |
| BR-05 | A failed criterion earns zero credit |
| BR-06 | A failure in any criterion of a category sets that category's error flag |
| BR-07 | Failures in criteria marked as critical are highlighted immediately |
| BR-08 | Supervisors can correct only their own evaluations, within a configurable period |
| BR-09 | An evaluation with errors follows the cycle: notified, coaching given, re-evaluation |

Scoring details: [evaluation-model-copc.md](evaluation-model-copc.md).
