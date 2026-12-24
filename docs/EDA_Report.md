# AI4I 2020 Predictive Maintenance Dataset: EDA Report

## Scope and source

This report describes the dataset downloaded by [`download_dataset.py`](../src/predictx/download_dataset.py), using the local file `data/raw/ai4i2020_raw.csv`. The source is the [UCI AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) (UCI dataset ID 601).

The analysis is descriptive and is based on the CSV present in the repository when this report was prepared.

## Dataset overview

| Measure | Result |
| --- | ---: |
| Rows | 10,000 |
| Columns | 12 |
| Machine failures | 339 (3.39%) |
| Non-failure rows | 9,661 (96.61%) |
| Missing values | 0 |
| Exact duplicate rows | 0 |

The target is strongly imbalanced: there are about 28.5 non-failure examples per failure example. Accuracy alone would therefore be an inadequate model-selection metric.

## Columns

| Column | Type | Description |
| --- | --- | --- |
| `Type` | Categorical | Product type (`L`, `M`, or `H`) |
| `Air temperature` | Numeric | Air temperature in kelvin |
| `Process temperature` | Numeric | Process temperature in kelvin |
| `Rotational speed` | Numeric | Rotational speed in rpm |
| `Torque` | Numeric | Torque in Nm |
| `Tool wear` | Numeric | Tool wear in minutes |
| `Machine failure` | Binary target | Overall machine-failure label |
| `TWF` | Binary flag | Tool wear failure |
| `HDF` | Binary flag | Heat dissipation failure |
| `PWF` | Binary flag | Power failure |
| `OSF` | Binary flag | Overstrain failure |
| `RNF` | Binary flag | Random failure |

## Numeric feature summaries

| Feature | Mean | Std. dev. | Min | Median | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| Air temperature | 300.00 | 2.00 | 295.30 | 300.10 | 304.50 |
| Process temperature | 310.01 | 1.48 | 305.70 | 310.10 | 313.80 |
| Rotational speed | 1,538.78 | 179.28 | 1,168 | 1,503 | 2,886 |
| Torque | 39.99 | 9.97 | 3.80 | 40.10 | 76.60 |
| Tool wear | 107.95 | 63.65 | 0 | 108 | 253 |

All five numeric features have a value in every row. Rotational speed has a maximum of 2,886 rpm, well above its median of 1,503 rpm; inspect its distribution and extreme observations before choosing transformations or outlier treatment.

## Categorical and target distributions

| Product type | Rows | Share |
| --- | ---: | ---: |
| `L` | 6,000 | 60.00% |
| `M` | 2,997 | 29.97% |
| `H` | 1,003 | 10.03% |

| Product type | Failures | Failure rate |
| --- | ---: | ---: |
| `L` | 235 | 3.92% |
| `M` | 83 | 2.77% |
| `H` | 21 | 2.09% |

These are descriptive rates; the differences do not establish that product type causes failure.

## Failure flags

| Flag | Rows flagged | Share of all rows | Flagged rows with `Machine failure = 1` |
| --- | ---: | ---: | ---: |
| `TWF` | 46 | 0.46% | 46 |
| `HDF` | 115 | 1.15% | 115 |
| `PWF` | 95 | 0.95% | 95 |
| `OSF` | 98 | 0.98% | 98 |
| `RNF` | 19 | 0.19% | 1 |

The flags are not mutually exclusive: among rows with a machine failure, 306 have one of these flags set, 23 have two, and one has three. Nine machine-failure rows have none of the five flags set. `RNF` is especially different in this file: 18 rows have `RNF = 1` while `Machine failure = 0`. These observed label relationships should be checked against the intended prediction target before training.

## Data quality and modeling considerations

- The CSV has no missing values or exact duplicate rows. The observed values are numeric where expected, and the binary labels contain 0/1 values.
- Because failures are rare, use stratified train/test splits and report metrics suited to imbalanced classification (for example, precision, recall, F1, and PR-AUC) alongside a confusion matrix.
- The failure-mode columns are tightly coupled to the overall failure label in this dataset. Exclude them from predictors when predicting `Machine failure` from pre-failure sensor data; otherwise, they can leak the outcome.
- Preserve `Type` as a categorical feature rather than treating its letters as an ordered numeric scale.
- The CSV contains no timestamp or explicit machine identifier. It does not support temporal validation or machine-level grouping on its own.
- Outlier rules should be applied only after checking domain context. Extreme sensor readings may be meaningful failure signals rather than data errors.

## Summary

The downloaded file is complete and contains 10,000 rows with a low prevalence of machine failures. It is suitable for an initial predictive-maintenance baseline, provided evaluation accounts for class imbalance and the failure-mode labels are kept out of predictors when they would reveal the target.
