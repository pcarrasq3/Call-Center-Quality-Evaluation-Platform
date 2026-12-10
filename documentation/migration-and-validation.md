# Historical migration and validation

## Why migrate

Starting the new platform with an empty history would have made it impossible to see trends or to compare the new model with the old one. The historical evaluations from the previous forms were therefore converted to the new model and loaded into a separate list.

No volumes, dates or results are published in this document.

## Steps

| Step | What was done | Purpose |
|---|---|---|
| 1. Profiling | The historical spreadsheet was analyzed field by field: identifiers, answer distributions, blanks, free-text reasons and evaluator information | Understand the data quality problems before designing the new model |
| 2. Agent catalog | Agent identifiers typed in different ways were unified into one catalog; ambiguous cases were marked for human review instead of being resolved automatically | Group results by agent reliably |
| 3. Call reason catalog | Free-text reasons were classified into a closed catalog | Analyze results by type of call |
| 4. Scale conversion | Answers on the previous scale were mapped to Met, Not met or Not applicable, and each criterion was assigned to its error category | Make historical and new results comparable |
| 5. Load | Converted records were loaded into the historical list, keeping the original evaluator, date, original score and original reason text | Keep the conversion auditable |
| 6. Reconciliation | The original score of every historical evaluation was recalculated from the migrated data and compared with the score produced by the previous process | Prove that nothing was lost or altered in the migration |
| 7. Impact of the new rules | The effect of the new scale on historical scores was measured and documented before rollout | Explain to users why scores under the new rules differ from the old ones |

## Validation result

The reconciliation in step 6 reproduced the previous process's average score exactly at one decimal place. This confirms that the migrated data matches its source. It is a validation of the migration, not a measure of service quality, and the figure itself is not published.

## Who did what

The profiling, conversion, load and reconciliation calculations were executed by the AI agent. The author defined the rules to apply, reviewed the agent's findings and decisions, and validated the results. See [ai-assisted-development.md](ai-assisted-development.md).

## Known limitations of the converted history

- The previous forms had no follow-up status, so the historical data cannot populate the follow-up pages of the report.
- The previous scale was applied differently by different evaluators. Converted results inherit that inconsistency, which is one reason the model includes calibration.
- Category results that depend on criteria with large evaluator differences should not be used to compare vendors until calibration has taken place.
