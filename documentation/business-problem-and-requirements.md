# Business problem and requirements

## Context

The customer service area of a Public Water Utility outsources part of its telephone service to two contact center vendors. Quality supervisors from the utility listen to recorded calls and evaluate the agents of both vendors. The results are used to give feedback to the vendors and to compare their performance.

## Previous process

| Step | How it worked |
|---|---|
| Capture | Two separate online forms: one for service calls and one for payment calls |
| Storage | Form responses accumulated in a spreadsheet |
| Analysis | Manual consolidation and comparison in the spreadsheet |
| Feedback | Handled outside the evaluation record |

## Problems identified

The analysis of the historical evaluations identified these problems. They are described qualitatively; no internal figures are published.

| # | Problem | Effect on the business |
|---|---|---|
| P1 | Two separate instruments for service and payment calls | Duplicate maintenance and manual consolidation |
| P2 | Agent identifiers typed by hand, with spacing and typing errors | Results could not be grouped reliably by agent |
| P3 | The evaluator was not recorded | Consistency between evaluators could not be measured or calibrated |
| P4 | Blank answers were counted as "not applicable" | Scores were inflated |
| P5 | The lowest point of the rating scale still gave partial credit | Scores were inflated; a failed behavior still earned points |
| P6 | The middle points of the scale were rarely used and were defined inconsistently | The scale behaved more like pass or fail than like a graded scale |
| P7 | The call reason was free text | Results could not be analyzed by type of call |
| P8 | A single average score per evaluation | The type of failure, and therefore the corrective action, was not visible |
| P9 | No structured follow-up with the vendor | It was not possible to confirm that an error had been corrected |

## Business objectives

| # | Objective | Problems addressed |
|---|---|---|
| O1 | Evaluate both call types and both vendors with one instrument and one standard | P1 |
| O2 | Make the data reliable at capture: controlled catalogs, mandatory explicit answers, automatic evaluator | P2, P3, P4, P7 |
| O3 | Make the score reflect performance: failed behaviors earn no credit | P5, P6 |
| O4 | Show what kind of failure happened, not only how much | P8 |
| O5 | Close the loop with the vendor | P9 |
| O6 | Keep historical results comparable with the new model | All |

## Functional requirements

| ID | Requirement | Objective |
|---|---|---|
| FR-01 | The app supports service and payment evaluations and loads the criteria for the selected call type | O1 |
| FR-02 | Agents, call reasons and criteria are selected from controlled lists; only active records are offered | O2 |
| FR-03 | The evaluator's identity is captured automatically from the signed-in account | O2 |
| FR-04 | Every criterion requires an explicit answer; "not applicable" is allowed only where defined and, for some criteria, requires a reason | O2 |
| FR-05 | The weighted score is calculated live and excludes "not applicable" answers | O3 |
| FR-06 | A failed criterion earns no credit | O3 |
| FR-07 | Each criterion belongs to one of four error categories, and the evaluation reports an error flag per category | O4 |
| FR-08 | Failures in critical criteria are flagged immediately on screen | O4 |
| FR-09 | The supervisor can correct their own recent evaluations within a configurable period | O2 |
| FR-10 | The result can be sent to the vendor from the app | O5 |
| FR-11 | Each evaluation with errors carries a follow-up status through to re-evaluation | O5 |
| FR-12 | Supervisors can add or deactivate agents without changing the app | O2 |
| FR-13 | Criteria can be added, changed or deactivated in a list, without republishing the app | O1 |
| FR-14 | Historical evaluations are converted to the new scale and kept apart from new evaluations | O6 |
| FR-15 | The report compares vendors, diagnoses by criterion, shows evaluator consistency and tracks follow-up | O1, O4, O5 |

## Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Use the organization's existing Microsoft 365 licensing; no premium connectors |
| NFR-02 | Access restricted to authorized quality supervisors |
| NFR-03 | Data stays within the organization's Microsoft 365 environment |
| NFR-04 | Changes to criteria and catalogs are made by business users, not by developers |
| NFR-05 | Report figures must reconcile with the source data |

## Out of scope

- Automated call scoring or speech analytics.
- Use of artificial intelligence in the operation of the platform.
- Changes to the vendors' own systems.
