# Evaluation and follow-up flow

## End-to-end flow

```mermaid
sequenceDiagram
    actor SUP as Quality supervisor
    participant APP as Canvas app
    participant SP as SharePoint lists
    participant VEN as Vendor
    participant BI as Power BI report

    SUP->>APP: Select call type, agent and call reason
    APP->>SP: Read active criteria for the call type
    SP-->>APP: Criteria with category, weight and allowed answers
    loop Each criterion
        SUP->>APP: Answer Met, Not met or Not applicable
        APP-->>SUP: Updated score and error flags
    end
    APP->>APP: Validate explicit answers and required reasons
    APP->>SP: Save evaluation (author captured automatically)
    alt Evaluation has errors
        SUP->>APP: Send result to vendor
        APP->>VEN: Email with the evaluation result
        VEN-->>SUP: Coaching given to the agent
        SUP->>APP: Update follow-up status
        SUP->>APP: Re-evaluate the agent
    end
    SP->>BI: Refresh
    BI-->>SUP: Vendor comparison, diagnosis, calibration, follow-up
```

## Follow-up states

```mermaid
stateDiagram-v2
    [*] --> NoError: Evaluation without errors
    [*] --> Notified: Evaluation with errors, sent to vendor
    Notified --> CoachingGiven: Vendor confirms coaching
    CoachingGiven --> ReEvaluated: New evaluation of the agent
    ReEvaluated --> [*]
    NoError --> [*]
```

The follow-up page of the report counts evaluations by state, the time they remain pending and errors that repeat after coaching.
