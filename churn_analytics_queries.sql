-- ============================================================
-- TELCO CUSTOMER CHURN — SQL ANALYTICS
-- Phase 5: 30+ Professional SQL Queries
-- ============================================================
-- Database: Telco_CustomerChurn
-- Table: customers
-- Author: Senior Data Analyst | May 2026
-- ============================================================

-- ══════════════════════════════════════════════════════════
-- SECTION 1: CUSTOMER OVERVIEW QUERIES
-- ══════════════════════════════════════════════════════════

-- Q1: Total Customer Count and Churn Breakdown
-- Business Purpose: Provides a high-level view of customer base health
SELECT 
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS active_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct,
    ROUND(SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS retention_rate_pct
FROM customers;

-- Q2: Customer Distribution by Contract Type with Churn Rate
-- Business Purpose: Identifies which contract types retain customers best
SELECT 
    Contract,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
    ROUND(AVG(tenure), 1) AS avg_tenure
FROM customers
GROUP BY Contract
ORDER BY churn_rate DESC;

-- Q3: Average Revenue Per User (ARPU) by Churn Status
-- Business Purpose: Quantifies the revenue profile of churned vs retained customers
SELECT 
    Churn,
    COUNT(*) AS customer_count,
    ROUND(AVG(MonthlyCharges), 2) AS arpu,
    ROUND(AVG(TotalCharges), 2) AS avg_lifetime_revenue,
    ROUND(AVG(tenure), 1) AS avg_tenure_months
FROM customers
GROUP BY Churn;

-- ══════════════════════════════════════════════════════════
-- SECTION 2: DEMOGRAPHIC ANALYSIS
-- ══════════════════════════════════════════════════════════

-- Q4: Churn Analysis by Gender
-- Business Purpose: Determines if gender influences churn behavior
SELECT 
    gender,
    COUNT(*) AS total,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY gender;

-- Q5: Senior Citizen Churn Analysis
-- Business Purpose: Identifies if senior citizens are at higher churn risk
SELECT 
    CASE WHEN SeniorCitizen = 1 THEN 'Senior' ELSE 'Non-Senior' END AS customer_type,
    COUNT(*) AS total,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges
FROM customers
GROUP BY SeniorCitizen;

-- Q6: Family Status Impact on Churn (Partner × Dependents)
-- Business Purpose: Cross-tabulates family demographics to identify retention patterns
SELECT 
    Partner,
    Dependents,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(tenure), 1) AS avg_tenure
FROM customers
GROUP BY Partner, Dependents
ORDER BY churn_rate DESC;

-- ══════════════════════════════════════════════════════════
-- SECTION 3: SUBSCRIPTION & SERVICE ANALYSIS
-- ══════════════════════════════════════════════════════════

-- Q7: Churn by Internet Service Type
-- Business Purpose: Pinpoints which internet service has the highest churn risk
SELECT 
    InternetService,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(MonthlyCharges), 2) AS avg_charges
FROM customers
GROUP BY InternetService
ORDER BY churn_rate DESC;

-- Q8: Churn by Payment Method
-- Business Purpose: Identifies payment-related friction points contributing to churn
SELECT 
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate DESC;

-- Q9: Impact of Tech Support on Churn (Fiber Optic Users Only)
-- Business Purpose: Evaluates whether tech support acts as a churn preventor
SELECT 
    TechSupport,
    COUNT(*) AS total,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
WHERE InternetService = 'Fiber optic'
GROUP BY TechSupport
ORDER BY churn_rate DESC;

-- Q10: Add-on Service Bundle Analysis
-- Business Purpose: Determines which service combinations reduce churn
SELECT 
    OnlineSecurity,
    OnlineBackup,
    DeviceProtection,
    TechSupport,
    COUNT(*) AS customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
WHERE InternetService != 'No'
GROUP BY OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport
HAVING COUNT(*) >= 50
ORDER BY churn_rate ASC
LIMIT 10;

-- ══════════════════════════════════════════════════════════
-- SECTION 4: FINANCIAL ANALYSIS
-- ══════════════════════════════════════════════════════════

-- Q11: Revenue Impact of Customer Churn
-- Business Purpose: Quantifies the dollar impact of churn on monthly and annual revenue
SELECT 
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2) AS monthly_revenue_lost,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END) * 12, 2) AS projected_annual_loss,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END) * 100.0 
          / SUM(MonthlyCharges), 2) AS revenue_loss_pct
FROM customers;

-- Q12: High-Value Customer Churn Analysis (Top Quartile by Monthly Charges)
-- Business Purpose: Monitors churn among the most valuable revenue-generating customers
SELECT 
    Churn,
    COUNT(*) AS customer_count,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue,
    ROUND(AVG(tenure), 1) AS avg_tenure
FROM customers
WHERE MonthlyCharges >= (SELECT PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY MonthlyCharges) FROM customers)
GROUP BY Churn;

-- Q13: Monthly Charges Tier Analysis
-- Business Purpose: Segments customers by spending level to identify price-sensitive churners
SELECT 
    CASE 
        WHEN MonthlyCharges < 35 THEN 'Low ($0-35)'
        WHEN MonthlyCharges < 65 THEN 'Medium ($35-65)'
        WHEN MonthlyCharges < 90 THEN 'High ($65-90)'
        ELSE 'Premium ($90+)'
    END AS spending_tier,
    COUNT(*) AS customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(tenure), 1) AS avg_tenure,
    ROUND(SUM(MonthlyCharges), 2) AS total_revenue
FROM customers
GROUP BY spending_tier
ORDER BY churn_rate DESC;

-- Q14: Customer Lifetime Value (CLV) Analysis
-- Business Purpose: Compares CLV between active and churned customers to estimate churn cost
SELECT 
    Churn,
    COUNT(*) AS customers,
    ROUND(AVG(MonthlyCharges * tenure), 2) AS avg_clv,
    ROUND(SUM(MonthlyCharges * tenure), 2) AS total_clv,
    ROUND(MIN(MonthlyCharges * tenure), 2) AS min_clv,
    ROUND(MAX(MonthlyCharges * tenure), 2) AS max_clv
FROM customers
GROUP BY Churn;

-- ══════════════════════════════════════════════════════════
-- SECTION 5: TENURE & BEHAVIORAL ANALYSIS
-- ══════════════════════════════════════════════════════════

-- Q15: Churn Rate by Tenure Group
-- Business Purpose: Identifies the critical tenure windows where churn risk peaks
SELECT 
    CASE 
        WHEN tenure BETWEEN 0 AND 6 THEN '0-6 months'
        WHEN tenure BETWEEN 7 AND 12 THEN '7-12 months'
        WHEN tenure BETWEEN 13 AND 24 THEN '13-24 months'
        WHEN tenure BETWEEN 25 AND 48 THEN '25-48 months'
        WHEN tenure BETWEEN 49 AND 60 THEN '49-60 months'
        ELSE '61-72 months'
    END AS tenure_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY tenure_group
ORDER BY churn_rate DESC;

-- Q16: Average Tenure by Service Bundle
-- Business Purpose: Identifies which service combinations lead to longest customer retention
SELECT 
    InternetService,
    Contract,
    ROUND(AVG(tenure), 1) AS avg_tenure,
    COUNT(*) AS customer_count,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY InternetService, Contract
ORDER BY avg_tenure DESC;

-- ══════════════════════════════════════════════════════════
-- SECTION 6: WINDOW FUNCTIONS & ADVANCED ANALYTICS
-- ══════════════════════════════════════════════════════════

-- Q17: Rank Customers by Revenue within Each Contract Type
-- Business Purpose: Identifies top revenue generators per contract segment for prioritized retention
SELECT 
    customerID,
    Contract,
    MonthlyCharges,
    RANK() OVER (PARTITION BY Contract ORDER BY MonthlyCharges DESC) AS revenue_rank,
    ROUND(PERCENT_RANK() OVER (PARTITION BY Contract ORDER BY MonthlyCharges), 4) AS percentile_rank
FROM customers
WHERE Churn = 'Yes'
ORDER BY Contract, revenue_rank
LIMIT 20;

-- Q18: Running Total of Revenue Lost by Payment Method
-- Business Purpose: Tracks cumulative revenue loss across payment methods for operational prioritization
SELECT 
    PaymentMethod,
    customerID,
    MonthlyCharges,
    SUM(MonthlyCharges) OVER (
        PARTITION BY PaymentMethod 
        ORDER BY MonthlyCharges DESC 
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_revenue_lost
FROM customers
WHERE Churn = 'Yes'
ORDER BY PaymentMethod, MonthlyCharges DESC;

-- Q19: Customer Churn Percentile Analysis
-- Business Purpose: Assigns churn risk percentiles based on monthly charges and tenure
SELECT 
    customerID,
    tenure,
    MonthlyCharges,
    Churn,
    NTILE(10) OVER (ORDER BY MonthlyCharges DESC) AS charge_decile,
    NTILE(10) OVER (ORDER BY tenure ASC) AS tenure_risk_decile
FROM customers
ORDER BY charge_decile, tenure_risk_decile;

-- Q20: Moving Average of Monthly Charges by Tenure (Simulated Cohort View)
-- Business Purpose: Smooths revenue trends across tenure periods to identify pricing inflection points
SELECT 
    tenure,
    COUNT(*) AS customers_at_tenure,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
    ROUND(AVG(AVG(MonthlyCharges)) OVER (
        ORDER BY tenure 
        ROWS BETWEEN 2 PRECEDING AND 2 FOLLOWING
    ), 2) AS moving_avg_charges,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY tenure
ORDER BY tenure;

-- ══════════════════════════════════════════════════════════
-- SECTION 7: CHURN SEGMENTATION QUERIES
-- ══════════════════════════════════════════════════════════

-- Q21: High-Risk Customer Identification
-- Business Purpose: Flags customers with the highest churn probability for targeted intervention
SELECT 
    customerID,
    tenure,
    Contract,
    InternetService,
    MonthlyCharges,
    TotalCharges,
    PaymentMethod,
    'HIGH RISK' AS risk_flag
FROM customers
WHERE Churn = 'No'
    AND Contract = 'Month-to-month'
    AND tenure < 12
    AND PaymentMethod = 'Electronic check'
    AND InternetService = 'Fiber optic'
ORDER BY MonthlyCharges DESC;

-- Q22: Loyal Customer Profile (Tenure > 48 months, Never Churned)
-- Business Purpose: Profiles the ideal loyal customer to guide acquisition targeting
SELECT 
    Contract,
    InternetService,
    PaymentMethod,
    COUNT(*) AS loyal_customers,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
    ROUND(AVG(tenure), 1) AS avg_tenure
FROM customers
WHERE tenure >= 48 AND Churn = 'No'
GROUP BY Contract, InternetService, PaymentMethod
HAVING COUNT(*) >= 20
ORDER BY loyal_customers DESC;

-- Q23: Short-Tenure Churner Profile (Left within 6 months)
-- Business Purpose: Diagnoses rapid churn to improve onboarding and early engagement
SELECT 
    InternetService,
    Contract,
    PaymentMethod,
    PaperlessBilling,
    COUNT(*) AS churners,
    ROUND(AVG(MonthlyCharges), 2) AS avg_charges
FROM customers
WHERE Churn = 'Yes' AND tenure <= 6
GROUP BY InternetService, Contract, PaymentMethod, PaperlessBilling
HAVING COUNT(*) >= 10
ORDER BY churners DESC;

-- Q24: Premium Customer Segment (Top 25% Revenue, Still Active)
-- Business Purpose: Identifies high-value customers to proactively protect
SELECT 
    customerID,
    tenure,
    MonthlyCharges,
    TotalCharges,
    Contract,
    InternetService,
    CASE 
        WHEN Contract = 'Month-to-month' AND tenure < 24 THEN 'AT RISK'
        WHEN Contract = 'Month-to-month' THEN 'MONITOR'
        ELSE 'STABLE'
    END AS retention_status
FROM customers
WHERE Churn = 'No'
    AND MonthlyCharges >= (SELECT PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY MonthlyCharges) FROM customers)
ORDER BY MonthlyCharges DESC;

-- ══════════════════════════════════════════════════════════
-- SECTION 8: KPI QUERIES
-- ══════════════════════════════════════════════════════════

-- Q25: Comprehensive KPI Dashboard Query
-- Business Purpose: Single query providing all executive-level KPIs
SELECT 
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate,
    ROUND(AVG(MonthlyCharges), 2) AS arpu,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2) AS monthly_revenue_lost,
    ROUND(AVG(tenure), 1) AS avg_tenure_months,
    ROUND(AVG(CASE WHEN Churn = 'No' THEN tenure END), 1) AS avg_active_tenure,
    SUM(CASE WHEN tenure >= 48 AND Churn = 'No' THEN 1 ELSE 0 END) AS loyal_customers,
    ROUND(SUM(CASE WHEN tenure >= 48 AND Churn = 'No' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS loyal_pct
FROM customers;

-- Q26: Month-over-Month Revenue Simulation (Grouped by Tenure as Proxy)
-- Business Purpose: Simulates revenue cohort trends across customer tenure lifecycle
SELECT 
    tenure AS months_active,
    COUNT(*) AS customers,
    ROUND(SUM(MonthlyCharges), 2) AS total_revenue,
    ROUND(AVG(MonthlyCharges), 2) AS avg_revenue,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_at_tenure,
    ROUND(SUM(MonthlyCharges) - LAG(SUM(MonthlyCharges), 1) OVER (ORDER BY tenure), 2) AS revenue_change
FROM customers
GROUP BY tenure
ORDER BY tenure;

-- Q27: Churn Propensity Scoring (Rule-Based)
-- Business Purpose: Assigns a heuristic churn propensity score for prioritization
SELECT 
    customerID,
    MonthlyCharges,
    tenure,
    Contract,
    InternetService,
    (CASE WHEN Contract = 'Month-to-month' THEN 3 WHEN Contract = 'One year' THEN 1 ELSE 0 END)
    + (CASE WHEN tenure < 12 THEN 3 WHEN tenure < 24 THEN 2 WHEN tenure < 48 THEN 1 ELSE 0 END)
    + (CASE WHEN PaperlessBilling = 'Yes' THEN 1 ELSE 0 END)
    + (CASE WHEN PaymentMethod = 'Electronic check' THEN 2 ELSE 0 END)
    + (CASE WHEN InternetService = 'Fiber optic' THEN 1 ELSE 0 END)
    + (CASE WHEN TechSupport = 'No' AND InternetService != 'No' THEN 1 ELSE 0 END)
    + (CASE WHEN OnlineSecurity = 'No' AND InternetService != 'No' THEN 1 ELSE 0 END)
    AS risk_score,
    Churn
FROM customers
WHERE Churn = 'No'
ORDER BY risk_score DESC
LIMIT 50;

-- Q28: Contract Migration Opportunity Analysis
-- Business Purpose: Identifies month-to-month customers likely to accept longer contracts
SELECT 
    CASE 
        WHEN tenure BETWEEN 12 AND 24 THEN 'Ready for 1-Year'
        WHEN tenure BETWEEN 24 AND 48 THEN 'Ready for 2-Year'
        WHEN tenure > 48 THEN 'Loyalty Reward Candidate'
        ELSE 'Too Early'
    END AS migration_opportunity,
    COUNT(*) AS eligible_customers,
    ROUND(AVG(MonthlyCharges), 2) AS avg_charges,
    ROUND(SUM(MonthlyCharges), 2) AS monthly_revenue_at_stake
FROM customers
WHERE Contract = 'Month-to-month' AND Churn = 'No'
GROUP BY migration_opportunity
ORDER BY monthly_revenue_at_stake DESC;

-- Q29: Service Upsell Opportunity Analysis
-- Business Purpose: Identifies customers without protective services for targeted upselling
SELECT 
    'No Online Security' AS upsell_opportunity,
    COUNT(*) AS eligible_customers,
    ROUND(AVG(MonthlyCharges), 2) AS avg_charges,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS current_churn_rate
FROM customers
WHERE OnlineSecurity = 'No' AND InternetService != 'No'

UNION ALL

SELECT 
    'No Tech Support',
    COUNT(*),
    ROUND(AVG(MonthlyCharges), 2),
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM customers
WHERE TechSupport = 'No' AND InternetService != 'No'

UNION ALL

SELECT 
    'No Device Protection',
    COUNT(*),
    ROUND(AVG(MonthlyCharges), 2),
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM customers
WHERE DeviceProtection = 'No' AND InternetService != 'No'

UNION ALL

SELECT 
    'No Online Backup',
    COUNT(*),
    ROUND(AVG(MonthlyCharges), 2),
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM customers
WHERE OnlineBackup = 'No' AND InternetService != 'No'
ORDER BY current_churn_rate DESC;

-- Q30: Executive Churn Summary with Year-over-Year Projection
-- Business Purpose: Projects the financial impact of current churn trends over 12 months
SELECT 
    'Current State' AS metric_period,
    COUNT(*) AS total_base,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS monthly_churners,
    ROUND(SUM(MonthlyCharges), 2) AS current_monthly_revenue,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2) AS monthly_loss,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END) * 12, 2) AS projected_annual_loss,
    ROUND(
        SUM(CASE WHEN Churn = 'No' THEN MonthlyCharges ELSE 0 END) 
        - (SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END) * 0.5)
    , 2) AS projected_monthly_revenue_after_reduction
FROM customers;
