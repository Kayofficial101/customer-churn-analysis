-- Churn Analysis SQL Queries

-- 1. Overall churn rate
SELECT 
    Churn,
    COUNT(*) AS customers,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 1) AS pct
FROM customers
GROUP BY Churn;

-- 2. Churn by contract type and internet service
SELECT 
    Contract,
    InternetService,
    COUNT(*) AS total,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS churn_rate
FROM customers
GROUP BY Contract, InternetService
ORDER BY churn_rate DESC;

-- 3. Revenue at risk from high-churn segments
SELECT 
    Contract,
    ROUND(SUM(MonthlyCharges), 2) AS monthly_revenue_at_risk
FROM customers
WHERE Churn = 'Yes'
GROUP BY Contract
ORDER BY monthly_revenue_at_risk DESC;
