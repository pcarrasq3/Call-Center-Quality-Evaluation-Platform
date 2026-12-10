# DAX: conceptual examples

> **Conceptual examples on synthetic data.** Written for this case study and based exclusively on the synthetic dataset in [data/](../data/). They are **not extracted from the production report** and have not been executed in Power BI as part of this repository. The reference values at the end were calculated in Python with the same logic, not produced by running this DAX.

## Model

The examples assume a single table `Evaluations` loaded from [`synthetic-evaluations.csv`](../data/synthetic-evaluations.csv), with one row per evaluation and criterion. Column descriptions: [data/README.md](../data/README.md).

## 1. Weighted score

Weighted average of the credit of all answered criteria in the current context, excluding "Not applicable" (its `credit` is empty).

```dax
Weighted Score =
VAR Scored =
    FILTER ( Evaluations, Evaluations[answer] <> "Not applicable" )
RETURN
    DIVIDE (
        SUMX ( Scored, Evaluations[weight] * Evaluations[credit] ),
        SUMX ( Scored, Evaluations[weight] )
    )
```

## 2. Average evaluation score

Averages the score of each evaluation, so long evaluations do not weigh more than short ones. The measure reference inside `AVERAGEX` evaluates `[Weighted Score]` for one evaluation at a time.

```dax
Average Evaluation Score =
AVERAGEX ( VALUES ( Evaluations[evaluation_id] ), [Weighted Score] )
```

## 3. Share of evaluations without error in a category

Used with `Evaluations[error_category]` on rows or in a slicer. An evaluation has an error in a category when at least one of its criteria in that category was "Not met".

```dax
% Without Error =
VAR EvaluationsInContext =
    VALUES ( Evaluations[evaluation_id] )
VAR EvaluationsWithError =
    CALCULATETABLE (
        VALUES ( Evaluations[evaluation_id] ),
        Evaluations[answer] = "Not met"
    )
RETURN
    DIVIDE (
        COUNTROWS ( EXCEPT ( EvaluationsInContext, EvaluationsWithError ) ),
        COUNTROWS ( EvaluationsInContext )
    )
```

## 4. Gap between vendors

Difference in percentage points between the two vendors in the current context. A negative value means Vendor A is below Vendor B.

```dax
Vendor Gap (pp) =
VAR VendorA =
    CALCULATE ( [Average Evaluation Score], Evaluations[vendor] = "Vendor A" )
VAR VendorB =
    CALCULATE ( [Average Evaluation Score], Evaluations[vendor] = "Vendor B" )
RETURN
    ( VendorA - VendorB ) * 100
```

In a report this gap should be shown with a margin of error, so that a small difference is not read as a real one.

## 5. Evaluator deviation

How far the selected evaluator's average is from the average of all other evaluators, in percentage points. Used on a calibration page with `Evaluations[evaluator_id]` on rows. A negative value means a stricter evaluator.

```dax
Evaluator Deviation (pp) =
VAR CurrentEvaluator =
    SELECTEDVALUE ( Evaluations[evaluator_id] )
VAR ThisEvaluator =
    [Average Evaluation Score]
VAR OtherEvaluators =
    CALCULATE (
        [Average Evaluation Score],
        Evaluations[evaluator_id] <> CurrentEvaluator
    )
RETURN
    IF ( NOT ISBLANK ( CurrentEvaluator ), ( ThisEvaluator - OtherEvaluators ) * 100 )
```

Evaluators who see different mixes of vendors are not directly comparable. Adding the vendor to the visual, or to the filter context, compares each evaluator with the others on the same vendor.

## Reference values on the synthetic data

Calculated in Python with the same logic, so a reader who loads the CSV into Power BI can check their results. **Synthetic, illustrative only.**

| Measure | Context | Value |
|---|---|---|
| Weighted Score | All rows | 65.6 % |
| Average Evaluation Score | All evaluations | 65.6 % |
| % Without Error | Compliance | 50.0 % |
| % Without Error | Critical to the Customer | 35.3 % |
| % Without Error | Critical to the Business | 45.4 % |
| % Without Error | Experience | 41.5 % |
| Vendor Gap (pp) | All evaluations | -5.3 |
| Evaluator Deviation (pp) | EVAL-01 | -6.4 |
| Evaluator Deviation (pp) | EVAL-02 | 4.3 |
| Evaluator Deviation (pp) | EVAL-03 | 2.7 |
| Evaluator Deviation (pp) | EVAL-04 | -0.5 |
