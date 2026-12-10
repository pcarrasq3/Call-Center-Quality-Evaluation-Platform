# AI-assisted development

## Two different things

| | AI-assisted development | Platform functionality |
|---|---|---|
| What it is | How the solution was **built**: an AI agent executed most of the technical work under the author's direction | What the platform **does** for its users |
| Uses AI? | Yes | **No.** Scores, flags and reports come from deterministic rules in Power Fx and DAX. Every evaluation is made by a human supervisor |

This repository does not claim that the platform uses artificial intelligence in its operation.

## Division of work

### Done directly by the author

| Competency | Activities |
|---|---|
| Business Analysis | Identified the problems of the previous process and the need for one standard for both vendors |
| Requirements Engineering | Defined the functional requirements and the scope, including one instrument for both call types, automatic evaluator capture, closed catalogs and vendor follow-up |
| Functional Solution Design | Selected the critical criteria; approved and adapted the four-category error model; set the target thresholds of the report; specified the layout of the quality dashboard page |
| AI-Assisted Development Oversight | Directed the agent step by step, approved or rejected its proposals, asked for changes and decided when each part was ready |
| Quality Assurance | Reviewed the agent's findings and validated results against the source data; decided how test records were handled; initiated UAT with the supervisors |
| Business Intelligence | Defined the questions the report had to answer and completed the final visual design of the main page in Power BI Desktop |
| Adoption | Managed access and licensing for the supervisors and requested the UAT instructions and the tutorial |

### Executed by the AI agent under the author's direction

| Area | Activities |
|---|---|
| Analysis | Profiling of the historical data and quantification of the effect of each proposed rule |
| Proposals | Proposed the four-category error model and the new answer scale for the author's approval |
| Build | Created the SharePoint lists and the canvas app, including Power Fx formulas |
| Data | Cleaned the catalogs, converted and loaded the historical evaluations and ran the reconciliation |
| BI | Built the Power BI semantic model, DAX measures and report pages |
| Documentation | Drafted the evaluation guide, the user instructions, the tutorial and status emails |

## How the work was controlled

- **Decisions stayed with the author.** The agent presented options with their consequences, quantified on the real data, and the author chose.
- **Evidence before acceptance.** Results were checked against the source data or against independently calculated control figures.
- **Human review where data was ambiguous.** Unclear cases were flagged for review instead of being resolved automatically.
- **Honest attribution.** Work done by the agent is described as such, in this repository and in the author's professional materials.

## Why this matters

The value the author brings is not writing the formulas but understanding the operation, defining the right problem and rules, directing the build and verifying that the result is correct. That is the skill set this case study is meant to demonstrate.
