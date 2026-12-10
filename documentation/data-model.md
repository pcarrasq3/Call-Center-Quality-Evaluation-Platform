# Data model

The platform stores its data in SharePoint lists within the organization's Microsoft 365 environment. The list and field names below are **descriptive English names written for this case study**. They show the structure of the solution, not the names used in the production tenant.

## Entity relationship diagram

```mermaid
erDiagram
    AGENTS ||--o{ EVALUATIONS : "is evaluated in"
    CALL_REASONS ||--o{ EVALUATIONS : "classifies"
    EVALUATION_CRITERIA ||--o{ EVALUATIONS : "defines the answers of"
    AGENTS ||--o{ HISTORICAL_EVALUATIONS : "was evaluated in"

    AGENTS {
        text AgentId
        text AgentName
        choice Vendor
        boolean Active
    }
    CALL_REASONS {
        text Reason
        text Code
        choice Group
        boolean Active
        number SortOrder
    }
    EVALUATION_CRITERIA {
        number CriterionNumber
        text Criterion
        choice CallType
        choice ErrorCategory
        choice AnswerType
        boolean AllowsNotApplicable
        boolean RequiresReason
        number Weight
        text MetWhen
        boolean Active
    }
    EVALUATIONS {
        choice CallType
        lookup Agent
        lookup CallReason
        boolean IsFollowUp
        text CriterionAnswers
        number Score
        boolean ErrorCompliance
        boolean ErrorCustomer
        boolean ErrorBusiness
        boolean ErrorExperience
        choice FollowUpStatus
        person CreatedBy
        datetime Created
    }
    HISTORICAL_EVALUATIONS {
        text Evaluator
        datetime EvaluationDate
        number OriginalScore
        number ConvertedScore
        text OriginalReason
    }
```

## Lists

| List | Purpose | Key design decisions |
|---|---|---|
| Agents | Master catalog of agents by vendor | Built from the historical data by unifying identifiers typed in different ways. The `Active` flag controls who appears in the app; deactivating an agent keeps their history |
| Call reasons | Closed catalog of call reasons | Replaces free text. Reasons are grouped so the report can analyze results by type of call |
| Evaluation criteria | Criteria for each call type | Each criterion carries its call type, error category, answer type, weight, whether it allows "not applicable", whether that requires a reason and a written definition of "met". The app and the report read this list, so criteria change without republishing |
| Evaluations | One record per evaluation captured in the app | Stores the answer to each criterion, the calculated score, the four error flags and the follow-up status. The evaluator is the record's author (`Created By`), captured automatically by SharePoint |
| Historical evaluations | Evaluations from the previous forms, converted to the new scale | Kept separate from new evaluations so the conversion is auditable. Each record keeps the original evaluator, date, original score and original call reason text |

## Design notes

- **Choice and yes/no columns instead of text** where possible, so the app renders drop-downs and validations without extra configuration.
- **No evaluator field.** Using the author of the record prevents anyone from saving an evaluation under another person's name.
- **Historical data in its own list.** The report combines both sources, but they never mix in storage.
- **Premium connectors avoided.** SharePoint lists were chosen over Dataverse because premium licensing was not available.

## What is not published

Real list and column names, site addresses, record counts, catalog contents and any data.
