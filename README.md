# Telecom Customer Churn Analysis

A reproducible **Python + SQL** case study using 7,043 deterministic synthetic customer records. The project turns churn indicators into a prioritized retention workflow and keeps the findings, recommendations and limitations separate.

> Data note: all records are synthetic. No employer or customer data is used.

![Churn rate by contract](visuals/churn_by_contract.svg)

## Start here

- [Read the case study](CASE_STUDY.md)
- [Review the analysis script](scripts/generate_and_analyze.py)
- [Inspect the SQL](sql/churn_queries.sql)
- [Check the data dictionary](DATA_DICTIONARY.md)

## Headline findings

- **28.4%** overall churn rate
- **37.7%** churn for month-to-month contracts versus **19.9%** for one-year and **13.4%** for two-year contracts
- **32.6%** churn among Fiber-optic customers
- **33.6%** churn without tech support versus **24.3%** with support
- **$134,997.74** in modeled monthly recurring revenue at risk

These are prioritization signals, not causal claims. A real retention decision would also need offer cost, service incidents, customer-acquisition cost and controlled experiment results.

## Repository map

| Path | Purpose |
|---|---|
| `data/telecom_churn.csv` | 7,043-row source dataset |
| `scripts/generate_and_analyze.py` | Data generation, KPI calculation and SVG output |
| `outputs/summary.json` | Machine-readable reconciliation of headline metrics |
| `sql/churn_queries.sql` | Segmentation, revenue-at-risk, retention queue and QA queries |
| `CASE_STUDY.md` | Business interpretation, recommendations and limitations |

## Reproduce

```bash
python scripts/generate_and_analyze.py
```

The script uses only Python's standard library and a fixed seed, so the output is portable and repeatable.
