# Solution architecture

## Component view

```mermaid
flowchart TB
    subgraph M365[Organization's Microsoft 365 environment]
        subgraph Capture[Capture]
            APP[Power Apps canvas app<br/>Power Fx: score, validations,<br/>critical error flags, record creation]
        end
        subgraph Data[SharePoint lists]
            AG[(Agents)]
            CR[(Call reasons)]
            EC[(Evaluation criteria)]
            EV[(Evaluations)]
            HI[(Historical evaluations)]
        end
        subgraph Analysis[Analysis]
            PQ[Power Query]
            SM[Power BI semantic model<br/>DAX measures]
            RP[Power BI report]
        end
        MAIL[Email to vendor]
    end

    SUP[Quality supervisors] --> APP
    AG --> APP
    CR --> APP
    EC --> APP
    APP --> EV
    APP --> MAIL
    AG --> PQ
    CR --> PQ
    EC --> PQ
    EV --> PQ
    HI --> PQ
    PQ --> SM --> RP
    RP --> SUP
```

## Components

| Component | Responsibility | Notes |
|---|---|---|
| Canvas app | Capture evaluations, calculate the score live, validate answers, flag critical errors, save records, send results to the vendor, maintain agents | Reads active records only from the master lists |
| Master lists (agents, call reasons, criteria) | Controlled catalogs and configuration of the evaluation model | Business users change criteria and catalogs without republishing the app |
| Evaluations list | One record per evaluation, with score, error flags and follow-up status | The evaluator is the record's author |
| Historical evaluations list | Previous evaluations converted to the new scale | Separate from new evaluations for auditability |
| Power Query and semantic model | Combine sources, exclude calibration evaluations, calculate measures | Native connectors only |
| Report | Vendor comparison, diagnosis, evaluator consistency and follow-up | Native visuals only |

## Architecture decisions

| Decision | Alternative considered | Reason |
|---|---|---|
| SharePoint lists as the data store | Dataverse | Premium licensing was not available |
| Configuration in lists (criteria, weights, categories) | Values written into the app's formulas | Business users can change the model without a developer |
| Evaluator captured from the record's author | A field selected by the evaluator | Accountability; nobody can save under another person's name |
| Historical data in a separate list | Mixing it with new evaluations | Auditability of the conversion |
| Native Power BI visuals | Custom visuals | Custom visuals may be restricted in the organization's environment |

## Security and access

- The app and report are shared only with authorized supervisors, using the organization's Microsoft 365 accounts.
- Data stays within the organization's Microsoft 365 environment.
- No component, address or identifier of the production environment is included in this repository.
