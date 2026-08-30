# Telecom customer churn analysis

A Python and SQL analysis of 7,043 customer records, built to turn churn patterns into a retention worklist.

> Data note: the customer records are generated for this project.

![Churn rate by contract](visuals/churn_by_contract.svg)

## Findings

- Overall churn: **28.4%**
- Month-to-month churn: **37.7%**, compared with **19.9%** on one-year contracts and **13.4%** on two-year contracts
- Fiber-optic churn: **32.6%**
- Churn without tech support: **33.6%**, compared with **24.3%** with support
- Modeled monthly recurring revenue at risk: **$134,997.74**

I would first test an annual-plan offer among high-value month-to-month accounts. Fiber and tech-support patterns need service-incident and experiment data before they can be treated as causes.

## Files

- [Case notes](CASE_STUDY.md)
- [Python analysis](scripts/generate_and_analyze.py)
- [SQL queries](sql/churn_queries.sql)
- [Data dictionary](DATA_DICTIONARY.md)
- [Source records](data/telecom_churn.csv)

## Rebuild

```bash
python scripts/generate_and_analyze.py
```

The script uses Python's standard library and a fixed seed.
