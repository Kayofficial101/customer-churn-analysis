-- Telecom churn case study
-- PostgreSQL-compatible queries for data/telecom_churn.csv loaded as customers.

-- 1. Overall churn rate.
SELECT
    COUNT(*) AS customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned,
    ROUND(100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*), 1) AS churn_rate_pct
FROM customers;

-- 2. Contract risk.
SELECT
    contract,
    COUNT(*) AS customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 1) AS churn_rate_pct
FROM customers
GROUP BY contract
ORDER BY churn_rate_pct DESC;

-- 3. Internet service and tech-support interaction.
SELECT
    internet_service,
    tech_support,
    COUNT(*) AS customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 1) AS churn_rate_pct
FROM customers
GROUP BY internet_service, tech_support
ORDER BY churn_rate_pct DESC;

-- 4. Early-tenure risk bands.
SELECT
    CASE
        WHEN tenure_months < 6 THEN '0-5 months'
        WHEN tenure_months < 12 THEN '6-11 months'
        WHEN tenure_months < 24 THEN '12-23 months'
        ELSE '24+ months'
    END AS tenure_band,
    COUNT(*) AS customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 1) AS churn_rate_pct
FROM customers
GROUP BY tenure_band
ORDER BY MIN(tenure_months);

-- 5. Monthly recurring revenue at risk.
SELECT
    contract,
    ROUND(SUM(monthly_charges), 2) AS monthly_revenue_at_risk
FROM customers
WHERE churn = 'Yes'
GROUP BY contract
ORDER BY monthly_revenue_at_risk DESC;

-- 6. High-risk list for a retention workflow.
SELECT
    customer_id,
    contract,
    internet_service,
    tech_support,
    payment_method,
    tenure_months,
    monthly_charges
FROM customers
WHERE churn = 'No'
  AND contract = 'Month-to-month'
  AND tenure_months < 6
  AND internet_service = 'Fiber optic'
  AND tech_support = 'No'
ORDER BY monthly_charges DESC;

-- 7. Data-quality checks.
SELECT
    COUNT(customer_id) - COUNT(DISTINCT customer_id) AS duplicate_customer_ids,
    COUNT(*) FILTER (WHERE monthly_charges < 0) AS negative_monthly_charges,
    COUNT(*) FILTER (WHERE churn IS NULL OR churn NOT IN ('Yes', 'No')) AS invalid_churn_values,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_ids
FROM customers;
