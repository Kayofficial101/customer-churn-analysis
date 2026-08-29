# Case study: prioritizing telecom retention work

## Question

Which customer segments show the strongest churn signals, and where should a retention team focus first?

## Findings

- Overall churn is **28.4%** in the synthetic dataset.
- Month-to-month customers churn at **37.7%**, compared with **19.9%** for one-year and **13.4%** for two-year contracts.
- Fiber-optic customers churn at **32.6%**, the highest rate among service types.
- Customers without tech support churn at **33.6%**, compared with **24.3%** for customers with support.
- Churned accounts represent **$134,997.74** in modeled monthly recurring revenue at risk.

## Recommended next steps

- Test an annual-plan offer for high-value month-to-month customers before applying a blanket discount.
- Break Fiber churn down by service incidents and geography; the association is a diagnostic signal, not proof that Fiber causes churn.
- Include tech-support adoption in early lifecycle outreach and test the effect on retention.
- Use the SQL high-risk list as an operational queue, then measure save rate and net revenue retained.

## Limitation

The dataset is synthetic and deliberately encodes several risk relationships. It demonstrates analysis design and reproducibility; it is not evidence about a real telecom provider.
