# Data dictionary

`data/telecom_churn.csv` contains 7,043 deterministic synthetic customer records. It contains no employer or customer data.

| Field | Meaning |
|---|---|
| `customer_id` | Synthetic customer identifier |
| `gender` | Synthetic demographic field |
| `senior_citizen` | Senior-citizen indicator |
| `tenure_months` | Months with the provider |
| `contract` | Month-to-month, one-year or two-year contract |
| `internet_service` | Fiber optic, DSL or none |
| `tech_support` | Support subscription status |
| `payment_method` | Billing payment method |
| `monthly_charges` | Monthly recurring charge (USD) |
| `total_charges` | Modeled cumulative charge (USD) |
| `churn` | Synthetic churn outcome |

The rules and fixed random seed are visible in `scripts/generate_and_analyze.py`.
