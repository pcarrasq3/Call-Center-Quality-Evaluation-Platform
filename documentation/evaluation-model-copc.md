# Evaluation model

## Positioning

The evaluation model uses **four error categories aligned with COPC principles and adapted to the operation's requirements**. It is not presented as the universal structure of the COPC standard, and the platform is not COPC certified. The categories were chosen because they separate errors by their consequence, which tells the organization what kind of corrective action to ask the vendor for.

The model was proposed by the AI agent during the analysis of the historical evaluations. The author approved it and adapted it to the operation, including the selection of critical criteria.

## Error categories

| Category | What an error in this category means |
|---|---|
| Compliance | A required step or procedure was not followed |
| Critical to the Customer | The customer was affected: wrong information, unresolved need or unvalidated access to their account |
| Critical to the Business | The organization was exposed: incorrect handling that creates operational or financial risk for the business |
| Experience | The interaction was correct but the quality of the experience fell short: courtesy, empathy, clarity, handling of the call |

Each criterion belongs to exactly one category. The category is stored with the criterion in its SharePoint list, so it can be changed without republishing the app.

## Answer scale

The previous scale gave partial credit to its lowest point and its middle points were rarely used. The new scale records whether the behavior happened.

| Answer | Credit | Notes |
|---|---|---|
| Met | 100 % | The behavior was complete and correct |
| Not met | 0 % | The behavior was missing, incomplete or wrong |
| Not applicable | Excluded | Only for criteria that allow it, always selected explicitly; some criteria require a reason |

A small number of criteria that describe genuinely graded behavior use a partial-credit level (for example, partially met). Which criteria use it is part of the internal configuration and is not published.

## Score

The evaluation score is the weighted average of the answered criteria, excluding "not applicable":

```
score = sum(weight × credit) / sum(weight)      over criteria not marked "not applicable"
```

Weights are stored with each criterion. Some criteria carry a higher weight than others; the specific weights are not published.

## Error flags

Each evaluation produces one flag per category:

```
category has error = at least one criterion of that category answered "Not met"
```

The report expresses these flags as the share of evaluations **without** an error in each category. This answers a different question from the score: not "how good was the call on average" but "how often does each type of failure happen".

## Critical criteria

Some criteria are marked as critical. A failure in a critical criterion is highlighted on screen as soon as it is entered, regardless of the overall score. The selection of critical criteria was made by the author. The list itself is internal and is not published.

## Calibration

Because the evaluator is now recorded, the report can compare each evaluator with the others on the same vendor. The model includes a calibration process in which evaluators score the same calls independently and compare their answers, using the report to decide which criteria to discuss.

## What is not published

Number of criteria per call type, the criteria themselves, their weights, which criteria are critical, which use partial credit, performance targets and any result of the organization.
