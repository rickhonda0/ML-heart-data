# COMP3608 A2

## Data schema

Schema for `heart-failure.csv` (and `heart-failure-test.csv`).

| Column | Type | Allowed values |
|---|---|---|
| `age` | categorical (ordinal) | `[40-50]`, `[51-60]`, `[61-70]`, `70plus` |
| `anaemia` | categorical (binary) | `yes`, `no` |
| `CPK` | categorical (ordinal) | `normal`, `high`, `very-high`, `severely-high` |
| `diabetes` | categorical (binary) | `yes`, `no` |
| `ejection_fraction` | categorical (ordinal) | `low`, `mildly-low`, `borderline`, `normal` |
| `high_blood_pressure` | categorical (binary) | `yes`, `no` |
| `platelets` | categorical (ordinal) | `low`, `normal`, `high`, `very-high` |
| `serum_creatinine` | categorical (ordinal) | `low`, `normal`, `high` |
| `serum_sodium` | categorical (ordinal) | `low`, `normal`, `high` |
| `sex` | categorical (binary) | `M`, `F` |
| `smoking` | categorical (binary) | `yes`, `no` |
| `class` | categorical (target, binary) | `died`, `survived` |

Every column is a discrete string — there are no numeric columns in this CSV (the underlying continuous variables have been pre-binned). `serum_creatinine` does include a rare `low` value (only one row in the source) in addition to `normal`/`high`.
