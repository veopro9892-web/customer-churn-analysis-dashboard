# 📊 Telco Customer Churn Analytics — End-to-End Data Analytics Project

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-30%2B_Queries-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-2ECC71?style=for-the-badge)

> **A comprehensive, recruiter-ready customer churn analytics project** analyzing 7,043 telecom customers to uncover churn drivers, quantify $1.67M annual revenue loss, and deliver actionable retention strategies.

---

## 🎯 Project Overview

This project delivers a **complete end-to-end customer churn analytics pipeline** for a telecommunications company. It combines data engineering, exploratory analysis, advanced analytics, and strategic business recommendations — structured as a professional portfolio piece suitable for Data Analyst, Business Analyst, and BI Analyst roles.

### Business Problem
A telecom company is experiencing a **26.5% customer churn rate**, resulting in a projected **$1.67M annual revenue loss**. The business needs to:
- Understand **why** customers are leaving
- Identify **who** is most likely to leave next
- Determine **what** actions can reduce churn

### Key Findings at a Glance

| KPI | Value |
|-----|-------|
| Total Customers | 7,043 |
| Churn Rate | 26.5% |
| Monthly Revenue Lost | $139,131 |
| Annual Revenue Loss (Projected) | $1,669,570 |
| ARPU (Avg Revenue Per User) | $64.76 |
| High-Risk Customers | 2,862 (40.6%) |
| Avg Customer Tenure | 32.4 months |

---

## 📂 Project Structure

```
Telco-Customer-Churn-Analytics/
│
├── 📄 README.md                           # Project documentation
├── 📊 churn_analysis_phase1_to_4.py       # Data Understanding, Cleaning, EDA, Feature Engineering
├── 📊 churn_advanced_analytics.py         # Feature Importance, Clustering, Anomaly Detection
│
├── 📁 data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv  # Original dataset
│
├── 📁 outputs/
│   ├── telco_churn_cleaned.csv            # Cleaned & feature-engineered dataset
│   └── 📁 charts/                         # All 26+ visualization outputs
│       ├── 01_churn_overview.png
│       ├── 02_churn_by_gender.png
│       ├── ... (26 professional charts)
│       └── 26_retention_opportunities.png
│
├── 📁 sql/
│   └── churn_analytics_queries.sql        # 30 professional SQL queries
│
└── 📁 docs/
    ├── dashboard_plan.md                  # Tableau/Power BI dashboard design
    ├── business_insights.md               # McKinsey-style business insights
    └── portfolio_assets.md                # Resume bullets, LinkedIn post, STAR stories
```

---

## 🔬 Methodology

### Phase 1 — Data Understanding
- Dataset: 7,043 customers × 21 features
- Target Variable: `Churn` (Yes/No)
- Features span demographics, services, billing, and account information

### Phase 2 — Data Cleaning
- Converted `TotalCharges` from string to numeric (11 blank values handled)
- Validated all categorical values — no anomalies detected
- Zero duplicates found
- No outliers via IQR method across key numerical features

### Phase 3 — Exploratory Data Analysis
Comprehensive analysis across 5 dimensions:
- **Customer Overview**: 26.5% churn rate, 1,869 churned customers
- **Demographics**: Senior citizens churn at 41.7% vs 23.6% for non-seniors
- **Subscriptions**: Month-to-month contracts show 42.7% churn rate
- **Financial**: Churned customers pay $74.44/month avg vs $61.27 for active
- **Behavioral**: 47.4% of customers with ≤6 months tenure churn

### Phase 4 — Feature Engineering
Created 11 new features:
| Feature | Description |
|---------|-------------|
| `CLV` | Customer Lifetime Value (MonthlyCharges × tenure) |
| `AvgMonthlyRevenue` | TotalCharges / tenure |
| `RiskScore` | Composite churn risk (0-11 scale) |
| `RiskCategory` | Low / Medium / High Risk |
| `TenureGroup` | 6 tenure buckets |
| `SpendingCategory` | Low / Medium / High / Premium |
| `NumServices` | Count of subscribed services |
| `EngagementScore` | Weighted services + tenure score |
| `CustomerSegment` | Premium Loyal / Budget Loyal / New / At-Risk / Mid-Tier |

### Phase 5 — SQL Analytics
30 production-ready SQL queries covering:
- Customer overview & KPI queries
- Demographic cross-tabulations
- Revenue impact analysis with window functions
- Customer ranking & percentile queries
- Churn propensity scoring
- Contract migration opportunities
- Service upsell analysis

### Phase 6 — KPI Dashboard
Executive-level metrics generated and visualized in KPI card format.

### Phase 9 — Advanced Analytics
- **Feature Importance**: Random Forest identifies Contract, tenure, MonthlyCharges as top drivers
- **Cramér's V**: Contract type (V=0.40) shows strongest categorical association with churn
- **K-Means Clustering**: 4 distinct customer segments identified
- **Anomaly Detection**: Z-score based outlier flagging
- **Retention Opportunity**: $91K+ monthly revenue at risk in high-risk active segment

---

## 📈 Key Visualizations

The project generates **26 professional-grade visualizations** including:

1. **Churn Overview** — Distribution pie & bar charts
2. **Demographic Analysis** — Gender, senior citizen, family status
3. **Subscription Analysis** — Contract, internet, payment, billing
4. **Financial Impact** — Revenue loss, monthly charges distribution
5. **Tenure Analysis** — Churn rate by tenure group with KDE
6. **Service Impact** — Add-on service effect on churn rates
7. **Correlation Heatmap** — Feature correlation matrix
8. **Customer Segmentation** — Segment distribution & churn rates
9. **Risk Analysis** — Risk score distribution by churn status
10. **KPI Dashboard** — Executive card-style metrics
11. **Feature Importance** — Random Forest feature ranking
12. **Clustering** — K-Means scatter & cluster profiles
13. **Retention Opportunities** — Revenue at risk & upsell analysis

---

## 🏗️ Technology Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3.10+ |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Machine Learning** | Scikit-Learn (Random Forest, K-Means) |
| **Statistical Analysis** | SciPy (Chi-squared, Cramér's V, Z-scores) |
| **SQL** | Standard SQL (PostgreSQL/MySQL compatible) |
| **Dashboard Design** | Tableau / Power BI (design specification included) |

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn scipy
```

### Run the Analysis
```bash
# Phase 1-4: Data Understanding, Cleaning, EDA, Feature Engineering
python churn_analysis_phase1_to_4.py

# Phase 9: Advanced Analytics
python churn_advanced_analytics.py
```

### Output
- Cleaned dataset: `outputs/telco_churn_cleaned.csv`
- All charts: `outputs/charts/`
- SQL queries: `sql/churn_analytics_queries.sql`

---

## 💡 Top Business Insights

### 1. Contract Structure is the #1 Churn Driver
Month-to-month customers churn at **42.7%** — nearly 4× the rate of annual contracts (11.3%) and 15× two-year contracts (2.8%). **Migrating even 25% of M2M customers to annual contracts could save ~$200K+ annually.**

### 2. First 6 Months are Critical
**47.4% of customers who churn do so within their first 6 months.** The onboarding experience is clearly failing to demonstrate value. A structured 90-day engagement program could dramatically reduce early-stage attrition.

### 3. Fiber Optic Customers are Dissatisfied
Despite paying premium prices ($91.50/month avg), Fiber optic customers churn at **41.9%** — the highest of any internet service type. This suggests a service quality or price-value perception gap.

### 4. Support Services Act as Retention Shields
Customers with Online Security churn at **14.6%** vs **41.8%** without. Tech Support shows a similar pattern. **Bundling protective services with internet packages could reduce churn by 60%+.**

### 5. Electronic Check Users are Flight Risks
**45.3% churn rate** for electronic check payers — double that of auto-pay methods. Incentivizing auto-pay enrollment with discounts would reduce both churn and payment friction.

---

## 👤 Author

**Data Analytics Portfolio Project**  
Built with professional-grade data analysis methodologies suitable for Data Analyst, Business Analyst, Customer Analytics, and BI Analyst roles.

---

## 📄 License

This project is for educational and portfolio purposes. Dataset sourced from IBM Sample Data Sets.
