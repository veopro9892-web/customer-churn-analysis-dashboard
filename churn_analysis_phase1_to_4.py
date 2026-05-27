"""
============================================================
TELCO CUSTOMER CHURN ANALYTICS — END-TO-END PROJECT
Phases 1–4: Data Understanding, Cleaning, EDA, Feature Engineering
============================================================
Author: Senior Data Analyst
Date: May 2026
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ──────────────────────────────────────────────────────────
# CONFIGURATION
# ──────────────────────────────────────────────────────────
DATA_PATH = r"D:\WA_Fn-UseC_-Telco-Customer-Churn.csv"
OUTPUT_DIR = r"c:\Data project\outputs"
CHARTS_DIR = r"c:\Data project\outputs\charts"

# Professional color palette
COLORS = {
    'primary': '#1E3A5F',
    'secondary': '#4A90D9',
    'accent': '#E74C3C',
    'success': '#2ECC71',
    'warning': '#F39C12',
    'dark': '#2C3E50',
    'light': '#ECF0F1',
    'churn': '#E74C3C',
    'no_churn': '#2ECC71',
}
PALETTE_CHURN = [COLORS['no_churn'], COLORS['churn']]
sns.set_theme(style='whitegrid', font_scale=1.1)
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.bbox'] = 'tight'
plt.rcParams['font.family'] = 'sans-serif'

# ══════════════════════════════════════════════════════════
# PHASE 1 — DATA UNDERSTANDING
# ══════════════════════════════════════════════════════════
print("=" * 70)
print("PHASE 1 — DATA UNDERSTANDING")
print("=" * 70)

df = pd.read_csv(DATA_PATH)

print(f"\n📊 Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"\n{'─'*50}")
print("COLUMN DATA TYPES:")
print(f"{'─'*50}")
print(df.dtypes.to_string())

print(f"\n{'─'*50}")
print("NULL VALUES:")
print(f"{'─'*50}")
null_counts = df.isnull().sum()
print(null_counts[null_counts > 0].to_string() if null_counts.sum() > 0 else "No null values found")

print(f"\n{'─'*50}")
print(f"DUPLICATES: {df.duplicated().sum()}")
print(f"{'─'*50}")

cat_cols = df.select_dtypes(include=['object']).columns.tolist()
num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
print(f"\nCategorical Columns ({len(cat_cols)}): {cat_cols}")
print(f"Numerical Columns ({len(num_cols)}): {num_cols}")

print(f"\n{'─'*50}")
print("FIRST 5 ROWS:")
print(f"{'─'*50}")
print(df.head().to_string())

print(f"\n{'─'*50}")
print("STATISTICAL SUMMARY:")
print(f"{'─'*50}")
print(df.describe().to_string())

# ══════════════════════════════════════════════════════════
# PHASE 2 — DATA CLEANING
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PHASE 2 — DATA CLEANING")
print("=" * 70)

# 1. TotalCharges — has spaces, convert to numeric
print("\n🔧 Converting TotalCharges to numeric...")
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
blanks = df['TotalCharges'].isnull().sum()
print(f"   Found {blanks} blank/invalid TotalCharges values")

# Fill blanks with 0 (new customers with tenure=0 have no charges yet)
df['TotalCharges'].fillna(0, inplace=True)

# 2. Remove duplicates
dups = df.duplicated(subset='customerID').sum()
print(f"\n🔧 Duplicate customerIDs: {dups}")
if dups > 0:
    df.drop_duplicates(subset='customerID', inplace=True)

# 3. Encode target variable
print("\n🔧 Encoding target variable 'Churn'...")
df['Churn_Binary'] = df['Churn'].map({'Yes': 1, 'No': 0})

# 4. SeniorCitizen — already 0/1, create label version
df['SeniorCitizen_Label'] = df['SeniorCitizen'].map({0: 'No', 1: 'Yes'})

# 5. String cleanup
print("🔧 Standardizing string values...")
for col in cat_cols:
    if col != 'customerID' and df[col].dtype == 'object':
        df[col] = df[col].str.strip()

# 6. Detect invalid values
print("\n🔧 Checking for invalid values...")
for col in cat_cols:
    if col != 'customerID':
        uniq = df[col].unique()
        print(f"   {col}: {uniq}")

# 7. Outlier analysis using IQR
print(f"\n{'─'*50}")
print("OUTLIER ANALYSIS (IQR Method):")
print(f"{'─'*50}")
for col in ['tenure', 'MonthlyCharges', 'TotalCharges']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = ((df[col] < lower) | (df[col] > upper)).sum()
    print(f"   {col}: Q1={Q1:.2f}, Q3={Q3:.2f}, IQR={IQR:.2f}, Outliers={outliers}")

print(f"\n✅ Cleaned dataset shape: {df.shape}")

# ══════════════════════════════════════════════════════════
# PHASE 4 — FEATURE ENGINEERING (before EDA to use in analysis)
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PHASE 4 — FEATURE ENGINEERING")
print("=" * 70)

# 1. Tenure Groups
bins_tenure = [0, 6, 12, 24, 48, 60, 72]
labels_tenure = ['0-6 mo', '7-12 mo', '13-24 mo', '25-48 mo', '49-60 mo', '61-72 mo']
df['TenureGroup'] = pd.cut(df['tenure'], bins=bins_tenure, labels=labels_tenure, include_lowest=True)
print("✅ Created TenureGroup")

# 2. Customer Lifetime Value (CLV)
df['CLV'] = df['MonthlyCharges'] * df['tenure']
print("✅ Created CLV (Customer Lifetime Value)")

# 3. Average Monthly Revenue
df['AvgMonthlyRevenue'] = np.where(df['tenure'] > 0, df['TotalCharges'] / df['tenure'], df['MonthlyCharges'])
print("✅ Created AvgMonthlyRevenue")

# 4. Spending Category
df['SpendingCategory'] = pd.cut(
    df['MonthlyCharges'],
    bins=[0, 35, 65, 90, 120],
    labels=['Low', 'Medium', 'High', 'Premium'],
    include_lowest=True
)
print("✅ Created SpendingCategory")

# 5. Number of services subscribed
service_cols = ['PhoneService', 'InternetService', 'OnlineSecurity', 'OnlineBackup',
                'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
def count_services(row):
    count = 0
    for col in service_cols:
        val = row[col]
        if val not in ['No', 'No phone service', 'No internet service']:
            count += 1
    return count

df['NumServices'] = df.apply(count_services, axis=1)
print("✅ Created NumServices")

# 6. Engagement Score (weighted combination of services and tenure)
df['EngagementScore'] = (df['NumServices'] / 8 * 50) + (df['tenure'] / 72 * 50)
print("✅ Created EngagementScore")

# 7. Customer Risk Score (higher = more likely to churn)
risk_factors = pd.DataFrame()
risk_factors['contract_risk'] = df['Contract'].map({'Month-to-month': 3, 'One year': 1, 'Two year': 0})
risk_factors['tenure_risk'] = np.where(df['tenure'] <= 12, 3, np.where(df['tenure'] <= 24, 2, np.where(df['tenure'] <= 48, 1, 0)))
risk_factors['billing_risk'] = np.where(df['PaperlessBilling'] == 'Yes', 1, 0)
risk_factors['payment_risk'] = np.where(df['PaymentMethod'] == 'Electronic check', 2, 0)
risk_factors['internet_risk'] = np.where(df['InternetService'] == 'Fiber optic', 1, 0)
risk_factors['support_risk'] = np.where((df['TechSupport'] == 'No') & (df['InternetService'] != 'No'), 1, 0)
risk_factors['security_risk'] = np.where((df['OnlineSecurity'] == 'No') & (df['InternetService'] != 'No'), 1, 0)
df['RiskScore'] = risk_factors.sum(axis=1)
df['RiskCategory'] = pd.cut(df['RiskScore'], bins=[-1, 3, 6, 11], labels=['Low Risk', 'Medium Risk', 'High Risk'])
print("✅ Created RiskScore and RiskCategory")

# 8. Customer Segment
conditions = [
    (df['tenure'] >= 48) & (df['MonthlyCharges'] >= 70),
    (df['tenure'] >= 48) & (df['MonthlyCharges'] < 70),
    (df['tenure'] < 12) & (df['Churn_Binary'] == 1),
    (df['tenure'] < 12),
    (df['MonthlyCharges'] >= 90),
]
choices = ['Premium Loyal', 'Budget Loyal', 'Short-Tenure Churner', 'New Customer', 'High-Value At-Risk']
df['CustomerSegment'] = np.select(conditions, choices, default='Mid-Tier')
print("✅ Created CustomerSegment")

print(f"\n📊 Final dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"New features: {[c for c in df.columns if c not in pd.read_csv(DATA_PATH).columns]}")

# Save cleaned + engineered dataset
df.to_csv(f"{OUTPUT_DIR}/telco_churn_cleaned.csv", index=False)
print(f"\n💾 Saved cleaned dataset to {OUTPUT_DIR}/telco_churn_cleaned.csv")

# ══════════════════════════════════════════════════════════
# PHASE 3 — EXPLORATORY DATA ANALYSIS
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PHASE 3 — EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# ── CUSTOMER OVERVIEW ────────────────────────────────────
total = len(df)
churned = df['Churn_Binary'].sum()
active = total - churned
churn_rate = churned / total * 100
retention_rate = 100 - churn_rate

print(f"\n{'─'*50}")
print("CUSTOMER OVERVIEW")
print(f"{'─'*50}")
print(f"  Total Customers:    {total:,}")
print(f"  Churned Customers:  {churned:,}")
print(f"  Active Customers:   {active:,}")
print(f"  Churn Rate:         {churn_rate:.1f}%")
print(f"  Retention Rate:     {retention_rate:.1f}%")

# ── CHART 1: Churn Distribution ─────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Customer Churn Overview', fontsize=16, fontweight='bold', color=COLORS['dark'])

# Pie chart
sizes = [active, churned]
labels_pie = [f'Active\n{active:,} ({retention_rate:.1f}%)', f'Churned\n{churned:,} ({churn_rate:.1f}%)']
wedges, texts = axes[0].pie(sizes, labels=labels_pie, colors=PALETTE_CHURN,
                             startangle=90, textprops={'fontsize': 12})
axes[0].set_title('Churn Distribution', fontsize=14, fontweight='bold')

# Bar chart
churn_counts = df['Churn'].value_counts()
bars = axes[1].bar(churn_counts.index, churn_counts.values, color=PALETTE_CHURN, edgecolor='white', linewidth=2)
for bar, val in zip(bars, churn_counts.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 30,
                f'{val:,}', ha='center', fontsize=13, fontweight='bold')
axes[1].set_title('Customer Count by Churn Status', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Number of Customers')
axes[1].set_xlabel('')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/01_churn_overview.png")
plt.close()
print("📊 Saved: 01_churn_overview.png")

# ── CHART 2: Churn by Gender ────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Churn Analysis by Gender', fontsize=16, fontweight='bold', color=COLORS['dark'])

ct = pd.crosstab(df['gender'], df['Churn'], normalize='index') * 100
ct[['No', 'Yes']].plot(kind='bar', stacked=True, ax=axes[0], color=PALETTE_CHURN, edgecolor='white')
axes[0].set_title('Churn Rate by Gender (%)', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Percentage')
axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=0)
axes[0].legend(title='Churn', loc='upper right')

gender_churn = df.groupby('gender')['Churn_Binary'].agg(['sum', 'count'])
gender_churn['rate'] = gender_churn['sum'] / gender_churn['count'] * 100
bars = axes[1].bar(gender_churn.index, gender_churn['rate'], color=[COLORS['secondary'], COLORS['accent']], edgecolor='white', linewidth=2)
for bar, val in zip(bars, gender_churn['rate']):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontsize=12, fontweight='bold')
axes[1].set_title('Churn Rate Comparison', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Churn Rate (%)')
axes[1].set_ylim(0, 40)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/02_churn_by_gender.png")
plt.close()
print("📊 Saved: 02_churn_by_gender.png")

# ── CHART 3: Churn by Senior Citizen ────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
ct = pd.crosstab(df['SeniorCitizen_Label'], df['Churn'])
ct.plot(kind='bar', ax=ax, color=PALETTE_CHURN, edgecolor='white', linewidth=1.5)
ax.set_title('Churn by Senior Citizen Status', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Senior Citizen')
ax.set_ylabel('Count')
ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
ax.legend(title='Churn')
for p in ax.patches:
    ax.annotate(f'{int(p.get_height()):,}', (p.get_x() + p.get_width()/2, p.get_height()),
                ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/03_churn_senior_citizen.png")
plt.close()
print("📊 Saved: 03_churn_senior_citizen.png")

# ── CHART 4: Churn by Partner / Dependents ──────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Churn by Family Status', fontsize=16, fontweight='bold', color=COLORS['dark'])

for i, col in enumerate(['Partner', 'Dependents']):
    ct = pd.crosstab(df[col], df['Churn'], normalize='index') * 100
    ct[['No', 'Yes']].plot(kind='bar', stacked=True, ax=axes[i], color=PALETTE_CHURN, edgecolor='white')
    axes[i].set_title(f'Churn Rate by {col}', fontsize=13, fontweight='bold')
    axes[i].set_ylabel('Percentage (%)')
    axes[i].set_xticklabels(axes[i].get_xticklabels(), rotation=0)
    axes[i].legend(title='Churn')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/04_churn_partner_dependents.png")
plt.close()
print("📊 Saved: 04_churn_partner_dependents.png")

# ── CHART 5: Churn by Contract Type ─────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
contract_churn = df.groupby('Contract')['Churn_Binary'].mean() * 100
contract_order = ['Month-to-month', 'One year', 'Two year']
contract_churn = contract_churn.reindex(contract_order)
colors_contract = [COLORS['accent'], COLORS['warning'], COLORS['success']]
bars = ax.bar(contract_churn.index, contract_churn.values, color=colors_contract, edgecolor='white', linewidth=2)
for bar, val in zip(bars, contract_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
ax.set_title('Churn Rate by Contract Type', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_ylabel('Churn Rate (%)')
ax.set_ylim(0, 55)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/05_churn_by_contract.png")
plt.close()
print("📊 Saved: 05_churn_by_contract.png")

# ── CHART 6: Churn by Internet Service ──────────────────
fig, ax = plt.subplots(figsize=(10, 6))
internet_churn = df.groupby('InternetService')['Churn_Binary'].mean() * 100
colors_internet = ['#3498DB', '#E74C3C', '#95A5A6']
internet_churn_sorted = internet_churn.sort_values(ascending=False)
bars = ax.bar(internet_churn_sorted.index, internet_churn_sorted.values, color=colors_internet, edgecolor='white', linewidth=2)
for bar, val in zip(bars, internet_churn_sorted.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
ax.set_title('Churn Rate by Internet Service Type', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_ylabel('Churn Rate (%)')
ax.set_ylim(0, 50)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/06_churn_by_internet.png")
plt.close()
print("📊 Saved: 06_churn_by_internet.png")

# ── CHART 7: Churn by Payment Method ────────────────────
fig, ax = plt.subplots(figsize=(12, 6))
payment_churn = df.groupby('PaymentMethod')['Churn_Binary'].mean() * 100
payment_churn_sorted = payment_churn.sort_values(ascending=False)
colors_pay = ['#E74C3C', '#F39C12', '#3498DB', '#2ECC71']
bars = ax.barh(payment_churn_sorted.index, payment_churn_sorted.values, color=colors_pay, edgecolor='white', linewidth=2)
for bar, val in zip(bars, payment_churn_sorted.values):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
            f'{val:.1f}%', ha='left', va='center', fontsize=12, fontweight='bold')
ax.set_title('Churn Rate by Payment Method', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Churn Rate (%)')
ax.set_xlim(0, 50)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/07_churn_by_payment.png")
plt.close()
print("📊 Saved: 07_churn_by_payment.png")

# ── CHART 8: Monthly Charges Distribution ───────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Financial Distribution Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

for churn_val, color, label in [(0, COLORS['no_churn'], 'Active'), (1, COLORS['churn'], 'Churned')]:
    subset = df[df['Churn_Binary'] == churn_val]['MonthlyCharges']
    axes[0].hist(subset, bins=30, alpha=0.7, color=color, label=label, edgecolor='white')
axes[0].set_title('Monthly Charges Distribution', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Monthly Charges ($)')
axes[0].set_ylabel('Frequency')
axes[0].legend()

for churn_val, color, label in [(0, COLORS['no_churn'], 'Active'), (1, COLORS['churn'], 'Churned')]:
    subset = df[df['Churn_Binary'] == churn_val]['TotalCharges']
    axes[1].hist(subset, bins=30, alpha=0.7, color=color, label=label, edgecolor='white')
axes[1].set_title('Total Charges Distribution', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Total Charges ($)')
axes[1].set_ylabel('Frequency')
axes[1].legend()
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/08_financial_distribution.png")
plt.close()
print("📊 Saved: 08_financial_distribution.png")

# ── FINANCIAL ANALYSIS ───────────────────────────────────
print(f"\n{'─'*50}")
print("FINANCIAL ANALYSIS")
print(f"{'─'*50}")
revenue_lost = df[df['Churn_Binary'] == 1]['MonthlyCharges'].sum()
total_revenue = df['MonthlyCharges'].sum()
print(f"  Total Monthly Revenue:       ${total_revenue:,.2f}")
print(f"  Revenue Lost to Churn:       ${revenue_lost:,.2f}")
print(f"  Revenue Loss %:              {revenue_lost/total_revenue*100:.1f}%")
print(f"  Avg Monthly Charges (Active): ${df[df['Churn_Binary']==0]['MonthlyCharges'].mean():.2f}")
print(f"  Avg Monthly Charges (Churned): ${df[df['Churn_Binary']==1]['MonthlyCharges'].mean():.2f}")

high_value_threshold = df['MonthlyCharges'].quantile(0.75)
high_value_customers = df[df['MonthlyCharges'] >= high_value_threshold]
hv_churn = high_value_customers['Churn_Binary'].mean() * 100
print(f"\n  High-Value Threshold:        ${high_value_threshold:.2f}")
print(f"  High-Value Customers:        {len(high_value_customers):,}")
print(f"  High-Value Churn Rate:       {hv_churn:.1f}%")

# ── CHART 9: Revenue Impact ─────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Revenue Impact of Customer Churn', fontsize=16, fontweight='bold', color=COLORS['dark'])

# Revenue lost pie
rev_kept = df[df['Churn_Binary'] == 0]['MonthlyCharges'].sum()
sizes = [rev_kept, revenue_lost]
labels_rev = [f'Retained Revenue\n${rev_kept:,.0f}', f'Lost Revenue\n${revenue_lost:,.0f}']
axes[0].pie(sizes, labels=labels_rev, colors=PALETTE_CHURN, autopct='%1.1f%%',
            startangle=90, textprops={'fontsize': 11})
axes[0].set_title('Monthly Revenue Split', fontsize=13, fontweight='bold')

# Monthly charges boxplot
data_box = [df[df['Churn_Binary'] == 0]['MonthlyCharges'], df[df['Churn_Binary'] == 1]['MonthlyCharges']]
bp = axes[1].boxplot(data_box, labels=['Active', 'Churned'], patch_artist=True,
                      boxprops=dict(linewidth=2), medianprops=dict(color='black', linewidth=2))
bp['boxes'][0].set_facecolor(COLORS['no_churn'])
bp['boxes'][1].set_facecolor(COLORS['churn'])
axes[1].set_title('Monthly Charges: Active vs Churned', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Monthly Charges ($)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/09_revenue_impact.png")
plt.close()
print("📊 Saved: 09_revenue_impact.png")

# ── CHART 10: Tenure vs Churn ───────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Tenure Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

# KDE plot
for churn_val, color, label in [(0, COLORS['no_churn'], 'Active'), (1, COLORS['churn'], 'Churned')]:
    subset = df[df['Churn_Binary'] == churn_val]['tenure']
    axes[0].hist(subset, bins=36, alpha=0.6, color=color, label=label, edgecolor='white', density=True)
axes[0].set_title('Tenure Distribution by Churn', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Tenure (months)')
axes[0].set_ylabel('Density')
axes[0].legend()

# Tenure group churn rate
tenure_churn = df.groupby('TenureGroup', observed=True)['Churn_Binary'].mean() * 100
colors_ten = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(tenure_churn)))
bars = axes[1].bar(range(len(tenure_churn)), tenure_churn.values, color=colors_ten, edgecolor='white', linewidth=1.5)
axes[1].set_xticks(range(len(tenure_churn)))
axes[1].set_xticklabels(tenure_churn.index, rotation=45, ha='right')
for bar, val in zip(bars, tenure_churn.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{val:.1f}%', ha='center', fontsize=10, fontweight='bold')
axes[1].set_title('Churn Rate by Tenure Group', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Churn Rate (%)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/10_tenure_analysis.png")
plt.close()
print("📊 Saved: 10_tenure_analysis.png")

# ── CHART 11: Services Analysis ─────────────────────────
fig, ax = plt.subplots(figsize=(12, 7))
services = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
service_churn = []
for s in services:
    rate_yes = df[df[s] == 'Yes']['Churn_Binary'].mean() * 100
    rate_no = df[df[s] == 'No']['Churn_Binary'].mean() * 100
    service_churn.append({'Service': s, 'With Service': rate_yes, 'Without Service': rate_no})

sdf = pd.DataFrame(service_churn)
x = np.arange(len(sdf))
width = 0.35
bars1 = ax.bar(x - width/2, sdf['With Service'], width, label='With Service', color=COLORS['success'], edgecolor='white')
bars2 = ax.bar(x + width/2, sdf['Without Service'], width, label='Without Service', color=COLORS['accent'], edgecolor='white')
ax.set_title('Impact of Add-on Services on Churn Rate', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_ylabel('Churn Rate (%)')
ax.set_xticks(x)
ax.set_xticklabels(sdf['Service'], rotation=30, ha='right')
ax.legend()
for bar in bars1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, f'{bar.get_height():.1f}%',
            ha='center', fontsize=9, fontweight='bold')
for bar in bars2:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, f'{bar.get_height():.1f}%',
            ha='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/11_services_impact.png")
plt.close()
print("📊 Saved: 11_services_impact.png")

# ── CHART 12: Correlation Heatmap ───────────────────────
fig, ax = plt.subplots(figsize=(14, 10))
numeric_for_corr = df[['tenure', 'MonthlyCharges', 'TotalCharges', 'Churn_Binary',
                        'SeniorCitizen', 'NumServices', 'EngagementScore', 'RiskScore', 'CLV']].copy()
corr = numeric_for_corr.corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r', center=0,
            square=True, linewidths=0.5, ax=ax,
            cbar_kws={'shrink': 0.8, 'label': 'Correlation'})
ax.set_title('Feature Correlation Heatmap', fontsize=16, fontweight='bold', color=COLORS['dark'])
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/12_correlation_heatmap.png")
plt.close()
print("📊 Saved: 12_correlation_heatmap.png")

# ── CHART 13: Customer Segmentation ─────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Customer Segmentation Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

seg_counts = df['CustomerSegment'].value_counts()
colors_seg = ['#1ABC9C', '#3498DB', '#E74C3C', '#F39C12', '#9B59B6', '#34495E']
axes[0].pie(seg_counts.values, labels=seg_counts.index, colors=colors_seg[:len(seg_counts)],
            autopct='%1.1f%%', startangle=140, textprops={'fontsize': 10})
axes[0].set_title('Customer Segment Distribution', fontsize=13, fontweight='bold')

seg_churn = df.groupby('CustomerSegment')['Churn_Binary'].mean() * 100
seg_churn_sorted = seg_churn.sort_values(ascending=True)
bars = axes[1].barh(seg_churn_sorted.index, seg_churn_sorted.values,
                     color=plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(seg_churn_sorted))),
                     edgecolor='white', linewidth=1.5)
for bar, val in zip(bars, seg_churn_sorted.values):
    axes[1].text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                f'{val:.1f}%', va='center', fontsize=11, fontweight='bold')
axes[1].set_title('Churn Rate by Customer Segment', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Churn Rate (%)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/13_customer_segmentation.png")
plt.close()
print("📊 Saved: 13_customer_segmentation.png")

# ── CHART 14: Risk Score Distribution ───────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Customer Risk Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

risk_churn = df.groupby('RiskCategory', observed=True)['Churn_Binary'].mean() * 100
colors_risk = [COLORS['success'], COLORS['warning'], COLORS['accent']]
bars = axes[0].bar(risk_churn.index, risk_churn.values, color=colors_risk, edgecolor='white', linewidth=2)
for bar, val in zip(bars, risk_churn.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
axes[0].set_title('Churn Rate by Risk Category', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Churn Rate (%)')

# Risk score distribution
axes[1].hist(df[df['Churn_Binary'] == 0]['RiskScore'], bins=range(0, 13), alpha=0.7,
             color=COLORS['no_churn'], label='Active', edgecolor='white')
axes[1].hist(df[df['Churn_Binary'] == 1]['RiskScore'], bins=range(0, 13), alpha=0.7,
             color=COLORS['churn'], label='Churned', edgecolor='white')
axes[1].set_title('Risk Score Distribution', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Risk Score')
axes[1].set_ylabel('Count')
axes[1].legend()
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/14_risk_analysis.png")
plt.close()
print("📊 Saved: 14_risk_analysis.png")

# ── CHART 15: Spending Category Analysis ────────────────
fig, ax = plt.subplots(figsize=(10, 6))
spend_churn = df.groupby('SpendingCategory', observed=True)['Churn_Binary'].mean() * 100
colors_spend = ['#2ECC71', '#F39C12', '#E67E22', '#E74C3C']
bars = ax.bar(spend_churn.index, spend_churn.values, color=colors_spend, edgecolor='white', linewidth=2)
for bar, val in zip(bars, spend_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
ax.set_title('Churn Rate by Spending Category', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_ylabel('Churn Rate (%)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/15_spending_category.png")
plt.close()
print("📊 Saved: 15_spending_category.png")

# ── CHART 16: Paperless Billing ─────────────────────────
fig, ax = plt.subplots(figsize=(8, 6))
pb_churn = df.groupby('PaperlessBilling')['Churn_Binary'].mean() * 100
bars = ax.bar(pb_churn.index, pb_churn.values, color=[COLORS['success'], COLORS['accent']], edgecolor='white', linewidth=2)
for bar, val in zip(bars, pb_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
ax.set_title('Churn Rate by Paperless Billing', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_ylabel('Churn Rate (%)')
ax.set_ylim(0, 40)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/16_paperless_billing.png")
plt.close()
print("📊 Saved: 16_paperless_billing.png")

# ── CHART 17: Number of Services vs Churn ───────────────
fig, ax = plt.subplots(figsize=(10, 6))
svc_churn = df.groupby('NumServices')['Churn_Binary'].mean() * 100
colors_svc = plt.cm.RdYlGn(np.linspace(0.8, 0.2, len(svc_churn)))
bars = ax.bar(svc_churn.index, svc_churn.values, color=colors_svc, edgecolor='white', linewidth=1.5)
for bar, val in zip(bars, svc_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=10, fontweight='bold')
ax.set_title('Churn Rate by Number of Services', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Number of Services Subscribed')
ax.set_ylabel('Churn Rate (%)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/17_services_count_churn.png")
plt.close()
print("📊 Saved: 17_services_count_churn.png")

# ── CHART 18: CLV Distribution ──────────────────────────
fig, ax = plt.subplots(figsize=(12, 6))
for churn_val, color, label in [(0, COLORS['no_churn'], 'Active'), (1, COLORS['churn'], 'Churned')]:
    subset = df[df['Churn_Binary'] == churn_val]['CLV']
    ax.hist(subset, bins=40, alpha=0.6, color=color, label=label, edgecolor='white')
ax.set_title('Customer Lifetime Value Distribution', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Customer Lifetime Value ($)')
ax.set_ylabel('Frequency')
ax.legend()
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/18_clv_distribution.png")
plt.close()
print("📊 Saved: 18_clv_distribution.png")

# ── CHART 19: Engagement Score vs Churn ─────────────────
fig, ax = plt.subplots(figsize=(12, 6))
ax.scatter(df[df['Churn_Binary'] == 0]['EngagementScore'],
           df[df['Churn_Binary'] == 0]['MonthlyCharges'],
           alpha=0.3, c=COLORS['no_churn'], label='Active', s=20)
ax.scatter(df[df['Churn_Binary'] == 1]['EngagementScore'],
           df[df['Churn_Binary'] == 1]['MonthlyCharges'],
           alpha=0.4, c=COLORS['churn'], label='Churned', s=20)
ax.set_title('Engagement Score vs Monthly Charges', fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Engagement Score')
ax.set_ylabel('Monthly Charges ($)')
ax.legend()
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/19_engagement_scatter.png")
plt.close()
print("📊 Saved: 19_engagement_scatter.png")

# ── CHART 20: Multi-variable Churn Heatmap ──────────────
fig, ax = plt.subplots(figsize=(12, 8))
churn_pivot = df.pivot_table(values='Churn_Binary', index='Contract',
                              columns='InternetService', aggfunc='mean') * 100
sns.heatmap(churn_pivot, annot=True, fmt='.1f', cmap='RdYlGn_r', ax=ax,
            linewidths=1, cbar_kws={'label': 'Churn Rate (%)'})
ax.set_title('Churn Rate: Contract Type × Internet Service', fontsize=15, fontweight='bold', color=COLORS['dark'])
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/20_churn_heatmap.png")
plt.close()
print("📊 Saved: 20_churn_heatmap.png")

# ══════════════════════════════════════════════════════════
# PHASE 6 — KPI GENERATION
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PHASE 6 — KPI GENERATION")
print("=" * 70)

arpu = df['MonthlyCharges'].mean()
avg_tenure = df['tenure'].mean()
high_risk = (df['RiskCategory'] == 'High Risk').sum()
high_risk_pct = high_risk / total * 100
loyal = (df['tenure'] >= 48).sum()
loyal_pct = loyal / total * 100
premium = (df['MonthlyCharges'] >= high_value_threshold).sum()
premium_pct = premium / total * 100

kpis = {
    'Total Customers': f"{total:,}",
    'Churn Rate': f"{churn_rate:.1f}%",
    'Retention Rate': f"{retention_rate:.1f}%",
    'Avg Revenue Per User (ARPU)': f"${arpu:.2f}",
    'Monthly Revenue Lost to Churn': f"${revenue_lost:,.2f}",
    'Annual Revenue Loss (Projected)': f"${revenue_lost * 12:,.2f}",
    'Avg Customer Tenure': f"{avg_tenure:.1f} months",
    'High-Risk Customers': f"{high_risk:,} ({high_risk_pct:.1f}%)",
    'Loyal Customers (48+ months)': f"{loyal:,} ({loyal_pct:.1f}%)",
    'Premium Customers': f"{premium:,} ({premium_pct:.1f}%)",
    'Total Monthly Revenue': f"${total_revenue:,.2f}",
}

for kpi, val in kpis.items():
    print(f"  📌 {kpi}: {val}")

# ── KPI Dashboard Chart ─────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('KEY PERFORMANCE INDICATORS — CUSTOMER CHURN DASHBOARD', fontsize=18, fontweight='bold',
             color=COLORS['dark'], y=1.02)

kpi_data = [
    ('Total Customers', f"{total:,}", COLORS['primary']),
    ('Churn Rate', f"{churn_rate:.1f}%", COLORS['accent']),
    ('Retention Rate', f"{retention_rate:.1f}%", COLORS['success']),
    ('ARPU', f"${arpu:.2f}", COLORS['secondary']),
    ('Revenue Lost/mo', f"${revenue_lost:,.0f}", COLORS['accent']),
    ('Avg Tenure', f"{avg_tenure:.0f} months", COLORS['warning']),
]

for idx, (title, value, color) in enumerate(kpi_data):
    row, col = divmod(idx, 3)
    ax = axes[row][col]
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.add_patch(plt.Rectangle((0.05, 0.05), 0.9, 0.9, facecolor=color, alpha=0.1,
                                edgecolor=color, linewidth=3, transform=ax.transAxes))
    ax.text(0.5, 0.65, value, fontsize=28, fontweight='bold', ha='center', va='center',
            transform=ax.transAxes, color=color)
    ax.text(0.5, 0.3, title, fontsize=14, ha='center', va='center',
            transform=ax.transAxes, color=COLORS['dark'])
    ax.axis('off')

plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/21_kpi_dashboard.png")
plt.close()
print("📊 Saved: 21_kpi_dashboard.png")

# ══════════════════════════════════════════════════════════
# SUMMARY STATISTICS FOR REPORT
# ══════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)
print(f"\n📁 All charts saved to: {CHARTS_DIR}")
print(f"📁 Cleaned data saved to: {OUTPUT_DIR}/telco_churn_cleaned.csv")
print(f"\n📊 Total charts generated: 21")

# Print segmentation summary
print(f"\n{'─'*50}")
print("CUSTOMER SEGMENTATION SUMMARY")
print(f"{'─'*50}")
for seg in df['CustomerSegment'].unique():
    seg_data = df[df['CustomerSegment'] == seg]
    print(f"\n  {seg}:")
    print(f"    Count:       {len(seg_data):,}")
    print(f"    Churn Rate:  {seg_data['Churn_Binary'].mean()*100:.1f}%")
    print(f"    Avg Monthly: ${seg_data['MonthlyCharges'].mean():.2f}")
    print(f"    Avg Tenure:  {seg_data['tenure'].mean():.1f} months")

print("\n✅ Phases 1-4 & 6 Complete!")
