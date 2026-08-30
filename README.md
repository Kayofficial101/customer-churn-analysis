# Telecom customer churn analysis

This project uses Python and SQL to find which customer groups show the highest churn and turn the result into a retention worklist.

## What I was trying to solve

An overall churn rate does not tell a retention team whom to contact first or what to test. The analysis needs to find useful segments, estimate the revenue attached to them and avoid presenting a pattern as a proven cause.

## What I did

1. Analyzed 7,043 customer records in Python.
2. Compared churn by contract, internet service and tech-support status.
3. Estimated monthly revenue attached to churned accounts.
4. Built a SQL queue that ranks high-risk customers by monthly revenue.
5. Proposed a first retention test and listed the data still needed.

![Churn rate by contract](visuals/churn_by_contract.svg)

## What I found

- Overall churn was **28.4%**.
- Month-to-month churn was **37.7%**, compared with **19.9%** for one-year contracts and **13.4%** for two-year contracts.
- Fiber-optic customers showed **32.6%** churn.
- Customers without tech support showed **33.6%** churn.
- Churned accounts represented **$134,997.74** in modelled monthly revenue.

I would first test an annual-plan offer among high-value month-to-month customers. The fibre and support patterns need service incidents, geography and experiment data before they can be treated as causes.

## Tools used

Python, SQL, segmentation and revenue-at-risk analysis.

## Main files

- [Case study](CASE_STUDY.md): findings, retention work and missing inputs
- [Python analysis](scripts/generate_and_analyze.py): segment and revenue calculations
- [SQL queries](sql/churn_queries.sql): segment summaries and customer queue
- [Customer data](data/telecom_churn.csv): records used in the analysis
- [Data dictionary](DATA_DICTIONARY.md): meaning of every field

The records were created for this project. Run `python scripts/generate_and_analyze.py` to rebuild the analysis.
