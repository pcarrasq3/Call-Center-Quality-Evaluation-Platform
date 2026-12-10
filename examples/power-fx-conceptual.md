# Power Fx: conceptual examples

> **Conceptual examples.** Written for this case study to illustrate the logic described in [functional-design.md](../documentation/functional-design.md) and [evaluation-model-copc.md](../documentation/evaluation-model-copc.md). They are **not extracted from the production application** and have not been executed as part of this repository. Control, list and column names are the descriptive names used in [data-model.md](../documentation/data-model.md), not production names.

The examples assume:

- A SharePoint list `EvaluationCriteria` with columns `CriterionNumber`, `Criterion`, `CallType` (choice), `ErrorCategory` (choice), `Weight`, `AllowsNotApplicable`, `RequiresReason` and `Active`.
- A drop-down `drpCallType` with the values `Service` and `Payment`.
- A local collection `colAnswers` that holds the answers of the evaluation in progress.

## 1. Load the criteria for the selected call type

Runs when the call type changes. Only active criteria are loaded, and two empty columns are added to hold the answer and the "not applicable" reason.

```powerfx
ClearCollect(
    colAnswers,
    AddColumns(
        SortByColumns(
            Filter(
                EvaluationCriteria,
                Active = true && CallType.Value = drpCallType.Selected.Value
            ),
            "CriterionNumber",
            SortOrder.Ascending
        ),
        Answer, "",
        NAReason, ""
    )
)
```

Each answer control in the gallery writes back to the collection:

```powerfx
// OnChange of the answer control inside the gallery
Patch(colAnswers, ThisItem, { Answer: rdoAnswer.Selected.Value })
```

## 2. Live weighted score

"Not applicable" answers and unanswered criteria are excluded. "Met" earns full credit, "Partially met" half, "Not met" none.

```powerfx
With(
    { scored: Filter(colAnswers, !IsBlank(Answer) && Answer <> "Not applicable") },
    If(
        IsEmpty(scored),
        Blank(),
        Sum(scored, Weight * Switch(Answer, "Met", 1, "Partially met", 0.5, 0))
            / Sum(scored, Weight)
    )
)
```

## 3. Error flag for a category

One expression per category. The same pattern drives the on-screen warning shown as soon as a failure is entered.

```powerfx
// true when at least one criterion of the category was answered "Not met"
!IsEmpty(
    Filter(
        colAnswers,
        ErrorCategory.Value = "Critical to the Customer" && Answer = "Not met"
    )
)
```

## 4. Validate and save

The save button is enabled only when the header is complete, every criterion has an explicit answer and every required reason is filled in. A blank is never treated as "not applicable".

```powerfx
// DisplayMode of the save button
If(
    !IsBlank(drpAgent.Selected) &&
    !IsBlank(drpCallReason.Selected) &&
    IsEmpty(Filter(colAnswers, IsBlank(Answer))) &&
    IsEmpty(Filter(colAnswers, Answer = "Not applicable" && RequiresReason && IsBlank(NAReason))),
    DisplayMode.Edit,
    DisplayMode.Disabled
)
```

```powerfx
// OnSelect of the save button
Patch(
    Evaluations,
    Defaults(Evaluations),
    {
        CallType: { Value: drpCallType.Selected.Value },
        Agent: { Id: drpAgent.Selected.ID, Value: drpAgent.Selected.AgentName },
        CallReason: { Id: drpCallReason.Selected.ID, Value: drpCallReason.Selected.Reason },
        IsFollowUp: tglFollowUp.Value,
        CriterionAnswers: JSON(ShowColumns(colAnswers, CriterionNumber, Answer, NAReason)),
        Score: varScore,
        ErrorCompliance: varErrorCompliance,
        ErrorCustomer: varErrorCustomer,
        ErrorBusiness: varErrorBusiness,
        ErrorExperience: varErrorExperience
    }
);
Notify("Evaluation saved", NotificationType.Success)
```

The evaluator is not part of the record sent by the app. SharePoint stores the signed-in user as the record's author (`Created By`), which is how the evaluator is identified.

## Notes

- `Filter` on a choice column of a SharePoint list may not be delegable. That is acceptable for a small configuration list such as the criteria, but it would not be for a large list.
- Storing the answers as a JSON text column is one possible design, chosen here for brevity. The production data structure is not published.
