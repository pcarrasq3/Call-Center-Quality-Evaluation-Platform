# Call Center Quality Evaluation Platform

**A case study in business analysis, functional solution design and AI-assisted development: replacing two disconnected call quality forms with an integrated evaluation platform built on Microsoft Power Platform.**

> **Implementation status:** User Acceptance Testing (UAT). This is the latest stage supported by documented evidence.
>
> **What this repository contains:** documentation, architecture diagrams, conceptual code examples and synthetic data. It does **not** contain the application, the report, configuration files or any data from the organization.
>
> **About the organization:** the platform was developed for the customer service area of a Public Water Utility. The organization, its contractors and its people are not named, and no internal figures are published. See [Data governance and privacy](documentation/data-governance-and-privacy.md).

---

## Project overview

Quality supervisors evaluate recorded calls handled by agents from two outsourced contact center vendors. Before this project, those evaluations were captured in two separate forms, one for service calls and one for payment calls, and consolidated by hand in a spreadsheet.

The project replaced both forms with a single canvas app in Power Apps, stored on SharePoint lists, and a Power BI report that compares both vendors with the same standard. The evaluation model itself was redesigned around four error categories aligned with COPC principles and adapted to the operation's requirements.

I led the initiative as Business Analyst and functional lead: I identified the business problem, defined the requirements and the evaluation rules, directed an AI agent that carried out most of the technical build, and validated its results against the source data.

## Business problem

Analysis of the previous process found problems that affected the reliability of the results, not only the effort needed to produce them:

- **Two disconnected instruments.** Service and payment calls were evaluated in separate forms, so results had to be consolidated manually.
- **Free-text identifiers.** Agent identifiers were typed by hand, with spacing and typing errors that prevented reliable grouping by agent.
- **No record of the evaluator.** The form did not capture who performed each evaluation, so consistency between evaluators could not be measured.
- **Inflated scores.** Blank answers were treated as "not applicable", and the lowest point of the previous rating scale still gave partial credit.
- **Uncontrolled call reasons.** The reason for the call was entered as free text, so results could not be analyzed by call type.
- **One average, no diagnosis.** A single score did not show what kind of failure occurred or what the vendor needed to correct.

Details: [Business problem and requirements](documentation/business-problem-and-requirements.md).

## Proposed solution

| Layer | Component | Purpose |
|---|---|---|
| Capture | Canvas app in Power Apps | One instrument for service and payment evaluations, with live scoring and validation |
| Data | SharePoint lists | Master data for agents, call reasons and evaluation criteria; one record per evaluation; a separate list for migrated historical evaluations |
| Analysis | Power BI report | Comparison of both vendors with the same standard, diagnosis by criterion, evaluator consistency and follow-up |
| Governance | Evaluation guide and calibration process | Shared definitions so the same call receives the same evaluation |

## Key features

1. Service and payment call evaluations in a single app, switching the criteria set by call type.
2. A closed catalog of call reasons instead of free text.
3. Configurable criteria sets for each call type, maintained in a SharePoint list so a criterion can change without republishing the app.
4. A four-category error model aligned with COPC principles: Compliance, Critical to the Customer, Critical to the Business and Experience.
5. Automatic weighted score, calculated while the supervisor evaluates.
6. Immediate flagging of errors in critical criteria.
7. Business rules and validations, including explicit "not applicable" answers.
8. Historical evaluations converted to the new scale and loaded for continuity of analysis.
9. Power BI pages for supervision and follow-up of results.
10. Evaluator comparison to support calibration and consistency.
11. Follow-up of each error with the vendor through to re-evaluation.
12. User guide, tutorial and instructions for supervisors.

Every feature is traced to its supporting document in [Traceability](#traceability).

## Solution architecture

```mermaid
flowchart LR
    S[Quality supervisor] --> A[Power Apps canvas app<br/>live score, validations,<br/>critical error flags]
    A --> E[(SharePoint list<br/>Evaluations)]
    M[(SharePoint lists<br/>Agents, Call reasons,<br/>Evaluation criteria)] --> A
    H[(SharePoint list<br/>Historical evaluations,<br/>converted to the new scale)] --> R
    E --> R[Power BI report<br/>vendor comparison, diagnosis,<br/>evaluator consistency, follow-up]
    M --> R
    A --> N[Result sent to the vendor]
    N --> F[Follow-up: notified,<br/>coaching given, re-evaluation]
    F --> E
```

More detail: [Solution architecture](architecture/solution-architecture.md) and [Evaluation flow](architecture/evaluation-flow.md).

## Technologies used

| Technology | Use in the project |
|---|---|
| Microsoft Power Apps (canvas app) | Evaluation app used by quality supervisors |
| Power Fx | Score calculation, validations, filters and record creation in the app |
| SharePoint lists | Data storage and master data, within the organization's Microsoft 365 environment |
| Microsoft Power BI | Semantic model and report |
| DAX | Measures for scores, error rates by category, vendor comparison and evaluator consistency |
| Power Query | Data preparation for the report |
| AI-assisted development | An AI agent, directed by the author, carried out most of the technical build (see [below](#ai-assisted-development-is-not-a-feature-of-the-platform)) |

Dataverse was considered and not used, because the required premium licensing was not available for this initiative.

## Business impact

The platform is in UAT, so this section describes the changes delivered, not measured operational results.

- **One standard for both vendors.** Both outsourced contact centers are evaluated with the same instrument, rules and criteria.
- **Diagnosis instead of a single average.** Each evaluation reports which of the four error categories failed, so corrective action can be directed to the right behavior.
- **Reliable master data.** Agents, call reasons and criteria come from controlled lists, which removes free-text entry errors.
- **Accountability and consistency.** The evaluator is recorded automatically, which makes it possible to compare evaluators and run calibration sessions.
- **Continuity.** Historical evaluations were converted to the new scale, so trends do not start from zero.
- **Closed loop with the vendor.** Errors move through notification, coaching and re-evaluation, with their status visible in the report.

No performance figures from the organization are published in this repository.

## My role and contributions

**Role:** Business Analyst and functional lead of the initiative, responsible for directing the AI-assisted development and validating its results.

| Competency | What I did directly |
|---|---|
| Business Analysis | Identified the problems of the previous process and the need to compare both vendors with one standard |
| Requirements Engineering | Defined the functional requirements: one instrument for both call types, automatic evaluator identification, closed catalogs and vendor follow-up |
| Functional Solution Design | Selected the critical criteria, approved and adapted the four-category error model, defined target thresholds for the report and specified the layout of the main report page |
| AI-Assisted Development Oversight | Directed the AI agent, approved or rejected its proposals and requested corrections throughout the build |
| Quality Assurance | Validated the agent's results against the source data, including the reconciliation of the historical migration, and coordinated UAT with the supervisors |
| Business Intelligence | Defined what the report had to answer, reviewed the control figures and completed the final visual design in Power BI Desktop |

**Executed by the AI agent under my direction:** exploratory analysis of the historical data, creation of the SharePoint lists and the app, Power Fx formulas, conversion and load of the historical evaluations, the Power BI semantic model and DAX measures, report pages, and drafts of the evaluation guide, emails and tutorial.

**Attribution note:** the four-category error model was proposed by the AI agent during the analysis. I approved it and adapted it to the operation, including the selection of critical criteria.

Full description: [AI-assisted development](documentation/ai-assisted-development.md).

## AI-assisted development is not a feature of the platform

Artificial intelligence was used to **build** the solution. The platform does **not** use AI in its operation: scores, flags and reports come from deterministic rules written in Power Fx and DAX, and every evaluation is made by a human supervisor.

## Technical implementation

| Topic | Document |
|---|---|
| Evaluation model, scale and scoring rules | [evaluation-model-copc.md](documentation/evaluation-model-copc.md) |
| App screens and evaluation flow | [functional-design.md](documentation/functional-design.md) |
| Lists, fields and relationships | [data-model.md](documentation/data-model.md) |
| Historical conversion and its validation | [migration-and-validation.md](documentation/migration-and-validation.md) |
| Report design | [bi-reporting-design.md](documentation/bi-reporting-design.md) |
| Validation and UAT | [uat-and-quality-assurance.md](documentation/uat-and-quality-assurance.md) |
| Power Fx logic | [power-fx-conceptual.md](examples/power-fx-conceptual.md) |
| DAX logic | [dax-conceptual.md](examples/dax-conceptual.md) |
| Synthetic data | [data/README.md](data/README.md) |

**The code examples are conceptual.** They were written for this case study to explain the logic, use the field names of the synthetic dataset and are not extracted from the production application or report.

## Data governance and privacy

- No data, configuration, screenshots, logos or documents from the organization are included.
- The organization, its vendors and its people are not named. Roles are used instead.
- Internal figures (volumes, catalog sizes, targets, results, vendor and evaluator indicators) are excluded.
- Operational settings that could identify internal processes are excluded.
- All data in [data/](data/) is synthetic and generated by a script with a fixed seed.

Full policy: [Data governance and privacy](documentation/data-governance-and-privacy.md).

## Project limitations

- The repository documents the solution; it does not contain the application or the report.
- Code examples are conceptual and have not been executed in Power Apps or Power BI as part of this repository.
- The latest documented stage is UAT. There is no evidence yet of production rollout or post-implementation results.
- The evaluation model is aligned with COPC principles and adapted to one operation. It is not presented as a COPC certification or as the standard's universal structure.
- Most of the technical build was carried out by an AI agent. My contribution is the analysis, the functional design, the direction of the build and the validation of results.

## Future enhancements

These follow from open items identified during the project:

- Run regular calibration sessions in which evaluators score the same calls, and track evaluator deviation over time.
- Complete UAT and incorporate the supervisors' feedback before production rollout.
- Populate the follow-up pages with evaluations captured in the new app, since the historical data had no follow-up status.
- Measure results after rollout before making any claim of quality improvement.

## Traceability

| Claim in this README | Supporting document |
|---|---|
| Problems of the previous process | [business-problem-and-requirements.md](documentation/business-problem-and-requirements.md) |
| Single app for service and payment calls; screens and flow | [functional-design.md](documentation/functional-design.md) |
| Catalogs, configurable criteria and data structure | [data-model.md](documentation/data-model.md) |
| Four-category model, scale, weights and critical criteria | [evaluation-model-copc.md](documentation/evaluation-model-copc.md) |
| Historical conversion and validation | [migration-and-validation.md](documentation/migration-and-validation.md) |
| Report pages, evaluator comparison and follow-up | [bi-reporting-design.md](documentation/bi-reporting-design.md) |
| UAT status and validation method | [uat-and-quality-assurance.md](documentation/uat-and-quality-assurance.md) |
| Role, attribution and use of AI | [ai-assisted-development.md](documentation/ai-assisted-development.md) |
| Exclusions and anonymization | [data-governance-and-privacy.md](documentation/data-governance-and-privacy.md) |
| Architecture and flow | [architecture/](architecture/) |

## Rights

© Pablo Carrasquillo Cardona. All rights reserved. Shared for portfolio review only. See [NOTICE.md](NOTICE.md).

## About

**Pablo Carrasquillo Cardona.** Business Analyst with more than 13 years in utility field operations, contact center operations and business intelligence, and a Master's in Applied Artificial Intelligence.

Portfolio: [pablocarrasquillocardona.netlify.app](https://pablocarrasquillocardona.netlify.app)
