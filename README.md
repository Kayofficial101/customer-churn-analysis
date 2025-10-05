# Telecom Customer Churn Analysis

## Business Problem
A telecom company loses ~26% of customers annually. Analyzed 7,000+ customer records to identify churn drivers and recommend retention strategies.

## Tools Used
- **Python** (Pandas, Matplotlib, Seaborn): Data cleaning, EDA, visualization
- **SQL**: Data extraction and cohort analysis
- **Excel**: Executive summary dashboard

## Key Insights
- Month-to-month contract customers churn at 42% vs 11% for annual contracts
- Customers without tech support churn 2.3x more than those with support
- Fiber optic users churn 30% more than DSL â€” potential service quality issue
- Tenure < 6 months is the highest-risk window (45% of all churn happens here)

## Recommendations
1. Incentivize annual contracts with 15-20% discount â€” ROI positive if churn drops by even 10%
2. Bundle tech support into base plans for fiber optic customers
3. Implement 90-day onboarding program to reduce early churn
4. Flag high-risk profiles (month-to-month + fiber + no support) for proactive retention calls
