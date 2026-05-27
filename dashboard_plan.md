# 📊 Dashboard Design Plan — Telco Customer Churn Analytics
## Tableau / Power BI Recruiter-Level Dashboard

---

## Dashboard Architecture

### Page 1: Executive Summary
**Purpose**: C-level overview of customer churn health metrics

**Layout**:
```
┌─────────────────────────────────────────────────────────────┐
│  [Company Logo]     TELCO CHURN ANALYTICS DASHBOARD         │
│  Date Range: [Slicer]   Region: [Slicer]                    │
├──────────┬──────────┬──────────┬──────────┬────────────────── │
│  TOTAL   │  CHURN   │ RETENTION│  ARPU    │  MONTHLY         │
│  7,043   │  26.5%   │  73.5%   │  $64.76  │  REVENUE LOST    │
│ customers│  ▼ 2.1%  │  ▲ 2.1%  │  ▼ $1.20 │  $139,131        │
├──────────┴──────────┴──────────┴──────────┴────────────────── │
│                                  │                           │
│  [Area Chart]                    │  [Donut Chart]            │
│  Monthly Revenue Trend           │  Churn vs Active          │
│  with Churn Impact Overlay       │  Distribution             │
│                                  │                           │
├──────────────────────────────────┼───────────────────────────│
│                                  │                           │
│  [Stacked Bar]                   │  [Gauge Chart]            │
│  Top 5 Churn Drivers             │  Revenue at Risk          │
│  (Contract, Internet, etc.)      │  vs Target                │
│                                  │                           │
└──────────────────────────────────┴───────────────────────────┘
```

**Charts**:
- KPI Cards: Total Customers, Churn Rate (with MoM trend arrow), Retention Rate, ARPU, Revenue Lost
- Area Chart: Monthly revenue trend with churn revenue loss overlay
- Donut Chart: Active vs Churned customer split
- Stacked Bar: Top 5 churn factors ranked by impact
- Gauge: Revenue at risk vs target threshold

**Filters/Slicers**: Date Range, Contract Type, Internet Service

---

### Page 2: Customer Churn Overview
**Purpose**: Deep-dive into churn patterns across all dimensions

**Layout**:
```
┌──────────────────────────────────────────────────────────────┐
│  CUSTOMER CHURN OVERVIEW                                      │
│  Contract: [Slicer]   Internet: [Slicer]   Gender: [Slicer]  │
├─────────────────────────────┬────────────────────────────────│
│                             │                                 │
│  [Grouped Bar Chart]        │  [100% Stacked Bar]             │
│  Churn Rate by Contract     │  Churn Rate by Internet         │
│  Type (M2M, 1yr, 2yr)      │  Service Type                   │
│                             │                                 │
├─────────────────────────────┼────────────────────────────────│
│                             │                                 │
│  [Horizontal Bar Chart]     │  [Heatmap]                      │
│  Churn Rate by Payment      │  Contract × Internet            │
│  Method                     │  Churn Cross-Tab                │
│                             │                                 │
├─────────────────────────────┴────────────────────────────────│
│                                                               │
│  [Line + Bar Combo Chart]                                     │
│  Tenure Distribution with Churn Rate Overlay                  │
│  X: Tenure Groups | Left Y: Count | Right Y: Churn Rate %    │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

**Charts**:
- Grouped Bar: Churn rate by contract type with customer counts
- 100% Stacked Bar: Internet service breakdown by churn status
- Horizontal Bar: Payment method churn rates (sorted descending)
- Heatmap: Contract × Internet cross-tabulated churn rates
- Combo Chart: Tenure histogram with churn rate line overlay

**Interactions**: Cross-filtering enabled across all charts

---

### Page 3: Financial Impact Analysis
**Purpose**: Revenue implications and financial risk assessment

**Layout**:
```
┌──────────────────────────────────────────────────────────────┐
│  FINANCIAL IMPACT ANALYSIS                                    │
├──────────┬──────────┬──────────┬──────────────────────────────│
│ MONTHLY  │ ANNUAL   │ HIGH-VAL │  REVENUE                     │
│ LOSS     │ LOSS     │ CHURN    │  AT RISK                     │
│ $139K    │ $1.67M   │ 32.7%    │  $119K/mo                    │
├──────────┴──────────┴──────────┴──────────────────────────────│
│                                │                               │
│  [Waterfall Chart]             │  [Scatter Plot]                │
│  Revenue Breakdown:            │  Customer Value Matrix:        │
│  Total → Retained → Lost      │  X: Tenure | Y: Monthly $      │
│                                │  Size: CLV | Color: Risk       │
│                                │                               │
├────────────────────────────────┼───────────────────────────────│
│                                │                               │
│  [Box Plot]                    │  [Treemap]                     │
│  Monthly Charges Distribution  │  Revenue by Customer           │
│  Active vs Churned             │  Segment                       │
│                                │                               │
└────────────────────────────────┴───────────────────────────────┘
```

**Charts**:
- KPI Cards: Monthly Loss, Projected Annual Loss, High-Value Churn Rate, Revenue at Risk
- Waterfall: Revenue flow from total through retained to lost
- Scatter: Customer value matrix (tenure × charges, colored by risk)
- Box Plot: Monthly charges comparison active vs churned
- Treemap: Revenue contribution by customer segment

---

### Page 4: Customer Segmentation
**Purpose**: Segment-level analysis for targeted retention strategies

**Layout**:
```
┌──────────────────────────────────────────────────────────────┐
│  CUSTOMER SEGMENTATION                                        │
│  Segment: [Slicer]   Risk Level: [Slicer]                    │
├─────────────────────────────┬────────────────────────────────│
│                             │                                 │
│  [Pie/Donut Chart]          │  [Radar/Spider Chart]           │
│  Segment Distribution       │  Segment Profile Comparison     │
│  with Customer Counts       │  (Tenure, Charges, Services,    │
│                             │   Risk, Engagement)             │
├─────────────────────────────┼────────────────────────────────│
│                             │                                 │
│  [Horizontal Bar Chart]     │  [Bubble Chart]                 │
│  Churn Rate by Segment      │  Segment Bubble Matrix          │
│  (sorted)                   │  X: Avg Tenure                  │
│                             │  Y: Avg Charges                 │
│                             │  Size: Count                    │
│                             │  Color: Churn Rate              │
├─────────────────────────────┴────────────────────────────────│
│  [Table/Matrix]                                               │
│  Segment Detail: Count | Churn Rate | Avg Revenue | Tenure    │
│  with conditional formatting                                  │
└──────────────────────────────────────────────────────────────┘
```

**Charts**:
- Donut: Segment distribution (Premium Loyal, Budget Loyal, Mid-Tier, New, At-Risk, Short-Tenure Churner)
- Radar: Multi-dimensional segment comparison
- Horizontal Bar: Churn rate by segment (gradient colored)
- Bubble: 4-dimensional segment visualization
- Matrix Table: Detailed segment metrics with conditional formatting

---

### Page 5: Retention Insights & Action Items
**Purpose**: Actionable retention recommendations with quantified impact

**Layout**:
```
┌──────────────────────────────────────────────────────────────┐
│  RETENTION INSIGHTS & RECOMMENDATIONS                         │
├──────────────────────────────────────────────────────────────│
│                                                               │
│  [Funnel Chart]                                               │
│  Customer Retention Funnel:                                   │
│  All → At-Risk → Intervention → Retained → Upsold            │
│                                                               │
├─────────────────────────────┬────────────────────────────────│
│                             │                                 │
│  [Bar Chart]                │  [KPI Cards Grid]               │
│  Service Upsell             │  Intervention Impact:           │
│  Opportunities:             │  • Contract Migration: -$200K   │
│  - Online Security: 2,037   │  • Service Bundle: -15% churn   │
│  - Tech Support: 2,027      │  • Auto-Pay Incentive: -8%      │
│  - Device Protection: 1,998 │  • Onboarding Program: -20%     │
│  - Online Backup: 1,989     │    early churn                  │
│                             │                                 │
├─────────────────────────────┴────────────────────────────────│
│  [Priority Matrix]                                            │
│  HIGH IMPACT ──────────────────────── LOW IMPACT              │
│  │ Contract     │ Service    │                                │
│  │ Migration    │ Upsell     │  HIGH EFFORT                  │
│  │──────────────│────────────│                                │
│  │ Auto-Pay     │ Price      │                                │
│  │ Incentive    │ Adjustment │  LOW EFFORT                   │
│  ──────────────────────────────                               │
└──────────────────────────────────────────────────────────────┘
```

---

## Design Specifications

### Color Palette
| Purpose | Color | Hex |
|---------|-------|-----|
| Active/Retained | Green | `#2ECC71` |
| Churned/At-Risk | Red | `#E74C3C` |
| Primary Blue | Blue | `#1E3A5F` |
| Secondary Blue | Light Blue | `#4A90D9` |
| Warning | Orange | `#F39C12` |
| Background | Light Gray | `#ECF0F1` |
| Dark Text | Dark Slate | `#2C3E50` |

### Typography
- **Titles**: Segoe UI Semibold, 18pt
- **Subtitles**: Segoe UI, 14pt
- **KPI Values**: Segoe UI Bold, 28pt
- **Body Text**: Segoe UI, 11pt

### Interactivity
- All slicers synced across pages
- Cross-filtering enabled on all charts
- Drill-through from summary to detail pages
- Tooltips showing customer count, churn rate, revenue impact
- Bookmarks for "At-Risk View" and "Loyal View" presets

### Dashboard UX Best Practices
1. **Information Hierarchy**: KPIs at top → Trends in middle → Details at bottom
2. **Color Consistency**: Red = negative/churn, Green = positive/retained
3. **Action-Oriented**: Every page has a "So What?" section
4. **Mobile Responsive**: Designed for desktop-first with mobile layout variant
5. **Performance**: Max 8 visuals per page, pre-aggregated measures

### Recommended Measures (DAX for Power BI)
```dax
Churn Rate = DIVIDE(
    CALCULATE(COUNTROWS(customers), customers[Churn] = "Yes"),
    COUNTROWS(customers), 0
)

Revenue Lost = CALCULATE(
    SUM(customers[MonthlyCharges]),
    customers[Churn] = "Yes"
)

ARPU = AVERAGE(customers[MonthlyCharges])

High Risk Count = CALCULATE(
    COUNTROWS(customers),
    customers[RiskCategory] = "High Risk",
    customers[Churn] = "No"
)
```

### Calculated Fields (Tableau)
```
// Churn Rate
SUM(IF [Churn] = "Yes" THEN 1 ELSE 0 END) / COUNT([Customer ID])

// Revenue at Risk
SUM(IF [RiskCategory] = "High Risk" AND [Churn] = "No"
    THEN [MonthlyCharges] ELSE 0 END)

// Customer Segment Color
IF [Churn Rate] > 0.3 THEN "High Risk"
ELSEIF [Churn Rate] > 0.15 THEN "Medium Risk"
ELSE "Low Risk"
END
```
