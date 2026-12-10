# Business intelligence and reporting design

## Purpose

The Power BI report answers four questions for the quality supervisors:

1. How do the two vendors compare when evaluated with the same standard?
2. Which criteria and which types of error explain the results?
3. Are evaluators applying the criteria consistently?
4. Are errors being corrected with the vendor?

## Semantic model

| Element | Design |
|---|---|
| Sources | The SharePoint lists described in [data-model.md](data-model.md), loaded with Power Query |
| Fact data | New evaluations and converted historical evaluations, combined in the model and kept separate in storage |
| Dimensions | Agents, vendors, call reasons, criteria and error categories, and evaluators |
| Exclusions | Calibration evaluations are excluded from performance results |
| Measures | Weighted score, share of evaluations without error by category, comparison between vendors, evaluator deviation and follow-up indicators |

Conceptual examples of these measures: [dax-conceptual.md](../examples/dax-conceptual.md).

## Report pages

| Page | What it shows | Question |
|---|---|---|
| Quality dashboard | Best and lowest scoring agents, distribution by vendor, errors by category and a ranked agent table, with period, vendor and call type filters. Layout specified by the author | 1, 2 |
| Summary | Results by error category against target thresholds, recent trend, vendor comparison and a control chart | 1 |
| Diagnosis by criterion | Compliance by criterion for each vendor with a heat map, a Pareto of failures and results by call reason | 2 |
| Agents | Each agent's result relative to what is expected for their number of evaluations, and a table ordered by coaching need | 2 |
| Evaluator calibration | Deviation of each evaluator from the others on the same vendor, by category and by criterion | 3 |
| Follow-up | Evaluations with errors by follow-up stage, time pending and repeat errors after coaching | 4 |

## Analytical choices

| Choice | Reason |
|---|---|
| Share of evaluations **without** error by category, alongside the score | Separates "how good on average" from "how often each failure happens" |
| Vendor differences shown with a margin of error | A small difference between vendors should not be read as a real gap |
| Control chart on the category results | Distinguishes normal month to month variation from a real change |
| Agents compared with what is expected for their number of evaluations | Agents with few evaluations naturally show more extreme results |
| Evaluator deviation compared within the same vendor | Evaluators may evaluate different mixes of vendors; comparing within the vendor isolates the evaluator effect |
| Only native Power BI visuals | Custom visuals may be restricted in the organization's environment |

## Who did what

The author defined the questions the report had to answer, set the target thresholds used on the summary page, specified the layout of the quality dashboard page and completed its final visual design in Power BI Desktop. The semantic model, the DAX measures and the other pages were built by the AI agent under the author's direction.

## What is not published

Screenshots, targets, results, vendor indicators, evaluator names and indicators, and the production report files.
