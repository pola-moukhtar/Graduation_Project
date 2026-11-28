# Feature and label harmonization guidance

## Names do not establish equivalence

Two fields with the same spelling may use different definitions, aggregation windows, directions, exclusions, or source logging behavior. Compare the data dictionary and calculation from each actual source. Document evidence and mark unverified mappings as unknown.

## Units and types

Agree on canonical types, units, timestamp/time-zone conventions, precision, and ranges. Convert only with a documented rule. Avoid mixing bytes with packets, seconds with milliseconds, or counts over different windows as though they were equivalent.

## Missing and incompatible features

Distinguish unavailable-by-source, not-observed, invalid, and genuinely missing values. Do not silently fill absent fields with zero. Decide and document imputation or omission using training data only. If definitions cannot be reconciled, retain source-specific features or separate prototype inputs rather than claiming equivalence.

## Label taxonomies

Keep original labels intact and build an explicit, reviewable mapping to any proposed shared taxonomy. Document ambiguous, multi-label, benign, and unknown cases. Never discard source labels or imply that differently defined attack categories are interchangeable.

## Leakage prevention

Fit transformations, feature selection, imputation, scaling, and other learned preprocessing on training data only, then apply the fitted steps to validation/test data. Keep the evaluation boundary untouched by model selection.

## Split boundaries

Random row splits can leak near-duplicate or temporally adjacent traffic across partitions. Where appropriate, split by time interval, capture, host, or scenario so evaluation better represents deployment. Explain the chosen boundary and check class coverage.

## Live parity

The eventual live extractor must compute the same feature semantics, types, units, windows, and missing-value behavior expected by the model. A matching column name alone is insufficient. Validate on controlled captures and version the schema and extractor together.

## Integration remains open

These practices support comparison of the independent CICIDS2017 and Zeek prototypes. They do not choose whether or how models are combined. Record evidence before an integration decision.
