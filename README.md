# Telecom customer churn analysis

This project uses Python and SQL to find which customer groups show the highest churn and convert the analysis into a retention worklist.

## The problem

An overall churn rate does not tell a retention team whom to contact first or what should be tested. The analysis needs to identify high-risk groups, estimate the revenue attached to them and separate useful patterns from unproven causes.

## What I did

- Analyzed 7,043 customer records in Python.
- Compared churn across contract type, internet service and tech-support status.
- Estimated monthly recurring revenue attached to churned accounts.
- Built a SQL list that ranks high-risk customers by monthly revenue.
- Proposed retention tests and the extra data needed before rollout.

![Churn rate by contract](visuals/churn_by_contract.svg)

## What I found

- Overall churn was **28.4%**.
- Month-to-month customers churned at **37.7%**, compared with **19.9%** for one-year contracts and **13.4%** for two-year contracts.
- Fiber-optic customers showed **32.6%** churn.
- Customers without tech support showed **33.6%** churn, compared with **24.3%** among customers with support.
- Churned accounts represented **$134,997.74** in modeled monthly recurring revenue.

I would first test an annual-plan offer among high-value month-to-month customers. Fiber and tech-support patterns need service incidents, geography and experiment data before they can be treated as causes.

## Project files

| File | What it contains |
|---|---|
| [Case notes](CASE_STUDY.md) | The findings, proposed retention work and missing inputs |
| [Python analysis](scripts/generate_and_analyze.py) | Data generation, segment analysis and revenue-at-risk calculation |
| [SQL queries](sql/churn_queries.sql) | Segment summaries and the high-risk customer queue |
| [Source records](data/telecom_churn.csv) | The customer records used in the project |
| [Data dictionary](DATA_DICTIONARY.md) | Meaning and format of every field |

The customer records were created for this project. Before using the approach with live customers, I would add offer cost, service history, recent complaints and acquisition cost.

## Rebuild

```bash
python scripts/generate_and_analyze.py
```

The script uses the Python standard library and a fixed seed.
