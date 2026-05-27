"""
============================================================
TELCO CUSTOMER CHURN — ADVANCED ANALYTICS
Phase 9: Feature Importance, Clustering, Anomaly Detection
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Configuration
OUTPUT_DIR = r"c:\Data project\outputs"
CHARTS_DIR = r"c:\Data project\outputs\charts"
COLORS = {
    'primary': '#1E3A5F', 'secondary': '#4A90D9', 'accent': '#E74C3C',
    'success': '#2ECC71', 'warning': '#F39C12', 'dark': '#2C3E50',
}
sns.set_theme(style='whitegrid', font_scale=1.1)
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.bbox'] = 'tight'

# Load cleaned data
df = pd.read_csv(f"{OUTPUT_DIR}/telco_churn_cleaned.csv")
print(f"Loaded cleaned dataset: {df.shape}")

# ══════════════════════════════════════════════════════════
# 1. FEATURE IMPORTANCE ANALYSIS
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("FEATURE IMPORTANCE ANALYSIS")
print("="*60)

# Prepare features
feature_cols = ['tenure', 'MonthlyCharges', 'TotalCharges', 'SeniorCitizen',
                'NumServices', 'EngagementScore', 'RiskScore', 'CLV']

# Encode categorical features
cat_features = ['gender', 'Partner', 'Dependents', 'PhoneService', 'InternetService',
                'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport',
                'StreamingTV', 'StreamingMovies', 'Contract', 'PaperlessBilling', 'PaymentMethod']

df_model = df.copy()
le_dict = {}
for col in cat_features:
    le = LabelEncoder()
    df_model[col] = le.fit_transform(df_model[col].astype(str))
    le_dict[col] = le

all_features = feature_cols + cat_features
X = df_model[all_features]
y = df_model['Churn_Binary']

# Train Random Forest for feature importance
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
rf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)

train_acc = rf.score(X_train, y_train)
test_acc = rf.score(X_test, y_test)
print(f"\nRandom Forest Accuracy: Train={train_acc:.4f}, Test={test_acc:.4f}")

# Feature importance
importance = pd.DataFrame({
    'Feature': all_features,
    'Importance': rf.feature_importances_
}).sort_values('Importance', ascending=True)

# Chart: Feature Importance
fig, ax = plt.subplots(figsize=(12, 10))
colors = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(importance)))
ax.barh(importance['Feature'], importance['Importance'], color=colors, edgecolor='white', linewidth=1.5)
ax.set_title('Feature Importance for Churn Prediction\n(Random Forest)', fontsize=16, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel('Importance Score')
for i, (val, feat) in enumerate(zip(importance['Importance'], importance['Feature'])):
    ax.text(val + 0.002, i, f'{val:.3f}', va='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/22_feature_importance.png")
plt.close()
print("Saved: 22_feature_importance.png")

# Print top features
print("\nTop 10 Most Important Features:")
for _, row in importance.tail(10).iterrows():
    print(f"  {row['Feature']:25s}: {row['Importance']:.4f}")

# ══════════════════════════════════════════════════════════
# 2. CORRELATION ANALYSIS (DEEP DIVE)
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("DEEP CORRELATION ANALYSIS")
print("="*60)

# Cramér's V for categorical variables with churn
def cramers_v(x, y):
    confusion_matrix = pd.crosstab(x, y)
    chi2 = stats.chi2_contingency(confusion_matrix)[0]
    n = confusion_matrix.sum().sum()
    phi2 = chi2 / n
    r, k = confusion_matrix.shape
    phi2corr = max(0, phi2 - ((k-1)*(r-1))/(n-1))
    rcorr = r - ((r-1)**2)/(n-1)
    kcorr = k - ((k-1)**2)/(n-1)
    return np.sqrt(phi2corr / min((kcorr-1), (rcorr-1))) if min(kcorr, rcorr) > 1 else 0

cat_corr = {}
for col in cat_features:
    cv = cramers_v(df[col], df['Churn'])
    cat_corr[col] = cv
    
cat_corr_df = pd.DataFrame(list(cat_corr.items()), columns=['Feature', "Cramer's V"]).sort_values("Cramer's V", ascending=True)

fig, ax = plt.subplots(figsize=(10, 8))
colors = plt.cm.YlOrRd(np.linspace(0.2, 0.9, len(cat_corr_df)))
ax.barh(cat_corr_df['Feature'], cat_corr_df["Cramer's V"], color=colors, edgecolor='white', linewidth=1.5)
ax.set_title("Categorical Feature Association with Churn\n(Cramér's V)", fontsize=15, fontweight='bold', color=COLORS['dark'])
ax.set_xlabel("Cramér's V (Association Strength)")
for i, (val, feat) in enumerate(zip(cat_corr_df["Cramer's V"], cat_corr_df['Feature'])):
    ax.text(val + 0.005, i, f'{val:.3f}', va='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/23_cramers_v_association.png")
plt.close()
print("Saved: 23_cramers_v_association.png")

print("\nCategorical Feature Association (Cramer's V) with Churn:")
for _, row in cat_corr_df.iterrows():
    strength = "Strong" if row["Cramer's V"] > 0.3 else "Moderate" if row["Cramer's V"] > 0.15 else "Weak"
    cv_val = row["Cramer's V"]
    print(f"  {row['Feature']:25s}: {cv_val:.4f} ({strength})")

# ══════════════════════════════════════════════════════════
# 3. CUSTOMER CLUSTERING
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("CUSTOMER CLUSTERING (K-Means)")
print("="*60)

cluster_features = ['tenure', 'MonthlyCharges', 'TotalCharges', 'NumServices']
scaler = StandardScaler()
X_cluster = scaler.fit_transform(df[cluster_features].values)

# Elbow method
inertias = []
silhouettes = []
K_range = range(2, 8)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_cluster)
    inertias.append(km.inertia_)
    silhouettes.append(silhouette_score(X_cluster, km.labels_))

# Optimal clusters
optimal_k = list(K_range)[np.argmax(silhouettes)]
print(f"Optimal K (by silhouette): {optimal_k}")

# Final clustering
km_final = KMeans(n_clusters=4, random_state=42, n_init=10)
df['Cluster'] = km_final.fit_predict(X_cluster)

# Chart: Cluster Analysis
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Customer Clustering Analysis (K-Means, k=4)', fontsize=16, fontweight='bold', color=COLORS['dark'])

# Scatter plot
scatter = axes[0].scatter(df['tenure'], df['MonthlyCharges'], c=df['Cluster'],
                          cmap='Set2', alpha=0.5, s=15, edgecolors='none')
axes[0].set_xlabel('Tenure (months)')
axes[0].set_ylabel('Monthly Charges ($)')
axes[0].set_title('Customer Clusters: Tenure vs Monthly Charges', fontsize=13, fontweight='bold')
plt.colorbar(scatter, ax=axes[0], label='Cluster')

# Cluster profile
cluster_profile = df.groupby('Cluster').agg({
    'tenure': 'mean',
    'MonthlyCharges': 'mean',
    'Churn_Binary': 'mean',
    'customerID': 'count'
}).rename(columns={'customerID': 'count', 'Churn_Binary': 'churn_rate'})
cluster_profile['churn_rate'] *= 100

x = range(len(cluster_profile))
bars = axes[1].bar(x, cluster_profile['churn_rate'],
                    color=['#1ABC9C', '#3498DB', '#E74C3C', '#F39C12'],
                    edgecolor='white', linewidth=2)
axes[1].set_xticks(x)
axes[1].set_xticklabels([f'Cluster {i}\n(n={cluster_profile.loc[i, "count"]:,.0f})' for i in cluster_profile.index])
for bar, val in zip(bars, cluster_profile['churn_rate']):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{val:.1f}%', ha='center', fontsize=12, fontweight='bold')
axes[1].set_title('Churn Rate by Cluster', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Churn Rate (%)')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/24_customer_clustering.png")
plt.close()
print("Saved: 24_customer_clustering.png")

print("\nCluster Profiles:")
for idx, row in cluster_profile.iterrows():
    print(f"  Cluster {idx}: {row['count']:.0f} customers, "
          f"Avg Tenure={row['tenure']:.1f}mo, "
          f"Avg Monthly=${row['MonthlyCharges']:.2f}, "
          f"Churn Rate={row['churn_rate']:.1f}%")

# ══════════════════════════════════════════════════════════
# 4. ANOMALY DETECTION
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("ANOMALY DETECTION")
print("="*60)

# Z-score based anomaly detection
anomaly_features = ['MonthlyCharges', 'TotalCharges', 'tenure']
z_scores = np.abs(stats.zscore(df[anomaly_features].values))
anomalies = (z_scores > 3).any(axis=1)
n_anomalies = anomalies.sum()
print(f"Anomalies detected (Z-score > 3): {n_anomalies}")

# Tenure-Charges anomaly detection
df['TenureChargeRatio'] = np.where(df['tenure'] > 0,
                                    df['TotalCharges'] / (df['tenure'] * df['MonthlyCharges']),
                                    0)
ratio_anomalies = df[(df['TenureChargeRatio'] < 0.8) | (df['TenureChargeRatio'] > 1.2)]
print(f"Billing anomalies (ratio outside 0.8-1.2): {len(ratio_anomalies)}")

# Chart: Anomaly Detection
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Anomaly Detection Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

normal = df[~anomalies]
anom = df[anomalies]
axes[0].scatter(normal['tenure'], normal['MonthlyCharges'], alpha=0.3, s=10, c=COLORS['secondary'], label='Normal')
if len(anom) > 0:
    axes[0].scatter(anom['tenure'], anom['MonthlyCharges'], alpha=0.8, s=40, c=COLORS['accent'], 
                    label=f'Anomaly (n={n_anomalies})', marker='x')
axes[0].set_title('Z-Score Anomaly Detection', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Tenure')
axes[0].set_ylabel('Monthly Charges')
axes[0].legend()

# Boxplot of key metrics
data_bp = [df['MonthlyCharges'], df['tenure'], df['TotalCharges'] / 100]
bp = axes[1].boxplot(data_bp, labels=['Monthly\nCharges', 'Tenure\n(months)', 'Total Charges\n(÷100)'],
                     patch_artist=True, boxprops=dict(linewidth=2),
                     medianprops=dict(color='black', linewidth=2))
colors_bp = [COLORS['secondary'], COLORS['success'], COLORS['warning']]
for patch, color in zip(bp['boxes'], colors_bp):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
axes[1].set_title('Distribution Outlier Analysis', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/25_anomaly_detection.png")
plt.close()
print("Saved: 25_anomaly_detection.png")

# ══════════════════════════════════════════════════════════
# 5. RETENTION OPPORTUNITY ANALYSIS
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("RETENTION OPPORTUNITY ANALYSIS")
print("="*60)

# Identify at-risk active customers
at_risk = df[(df['Churn_Binary'] == 0) & (df['RiskScore'] >= 7)]
print(f"\nAt-Risk Active Customers (Risk Score >= 7): {len(at_risk)}")
print(f"  Total Monthly Revenue at Risk: ${at_risk['MonthlyCharges'].sum():,.2f}")
print(f"  Avg Monthly Charges: ${at_risk['MonthlyCharges'].mean():.2f}")
print(f"  Avg Tenure: {at_risk['tenure'].mean():.1f} months")

# Contract migration opportunities
mtm_active = df[(df['Churn_Binary'] == 0) & (df['Contract'] == 'Month-to-month')]
print(f"\nMonth-to-Month Active Customers: {len(mtm_active)}")
print(f"  Revenue at Stake: ${mtm_active['MonthlyCharges'].sum():,.2f}/month")
print(f"  If 50% convert to annual: Save ~${mtm_active['MonthlyCharges'].sum() * 0.5 * 0.15:,.2f}/month in churn")

# Service upsell opportunities
internet_no_security = df[(df['InternetService'] != 'No') & (df['OnlineSecurity'] == 'No') & (df['Churn_Binary'] == 0)]
internet_no_support = df[(df['InternetService'] != 'No') & (df['TechSupport'] == 'No') & (df['Churn_Binary'] == 0)]
print(f"\nUpsell Opportunities:")
print(f"  Internet users without Online Security: {len(internet_no_security)} customers")
print(f"  Internet users without Tech Support: {len(internet_no_support)} customers")

# Chart: Retention Opportunity
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Retention Opportunity Analysis', fontsize=16, fontweight='bold', color=COLORS['dark'])

# At-risk revenue
risk_revenue = df[df['Churn_Binary'] == 0].groupby('RiskCategory', observed=True)['MonthlyCharges'].sum()
risk_colors = [COLORS['success'], COLORS['warning'], COLORS['accent']]
axes[0].pie(risk_revenue, labels=[f'{idx}\n${val:,.0f}/mo' for idx, val in risk_revenue.items()],
            colors=risk_colors, autopct='%1.1f%%', startangle=90, textprops={'fontsize': 10})
axes[0].set_title('Monthly Revenue by Risk Category\n(Active Customers Only)', fontsize=12, fontweight='bold')

# Upsell opportunities
upsell_data = {
    'Online\nSecurity': len(internet_no_security),
    'Tech\nSupport': len(internet_no_support),
    'Device\nProtection': len(df[(df['InternetService'] != 'No') & (df['DeviceProtection'] == 'No') & (df['Churn_Binary'] == 0)]),
    'Online\nBackup': len(df[(df['InternetService'] != 'No') & (df['OnlineBackup'] == 'No') & (df['Churn_Binary'] == 0)]),
}
bars = axes[1].bar(upsell_data.keys(), upsell_data.values(),
                    color=[COLORS['accent'], COLORS['warning'], COLORS['secondary'], COLORS['success']],
                    edgecolor='white', linewidth=2)
for bar, val in zip(bars, upsell_data.values()):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
                f'{val:,}', ha='center', fontsize=12, fontweight='bold')
axes[1].set_title('Service Upsell Opportunities\n(Active Customers Without Service)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Number of Customers')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/26_retention_opportunities.png")
plt.close()
print("Saved: 26_retention_opportunities.png")

# ══════════════════════════════════════════════════════════
# 6. CHURN PREDICTION PREPARATION
# ══════════════════════════════════════════════════════════
print("\n" + "="*60)
print("CHURN PREDICTION PREPARATION SUMMARY")
print("="*60)

print(f"""
Model-Ready Dataset:
  Features:      {len(all_features)} ({len(feature_cols)} numerical + {len(cat_features)} categorical)
  Target:        Churn_Binary (0/1)
  Class Balance: {(y==0).sum()} active ({(y==0).mean()*100:.1f}%) vs {(y==1).sum()} churned ({(y==1).mean()*100:.1f}%)
  
Recommended Models:
  1. Logistic Regression (baseline)
  2. Random Forest (feature importance)
  3. XGBoost (best accuracy)
  4. LightGBM (fast training)
  
Preprocessing Needed:
  - Label/One-Hot encoding for categoricals
  - Feature scaling for distance-based models
  - SMOTE for class imbalance (26.5% minority class)
  
Random Forest Baseline:
  Train Accuracy: {train_acc:.4f}
  Test Accuracy:  {test_acc:.4f}
""")

print("\n" + "="*60)
print("ADVANCED ANALYTICS COMPLETE")
print("="*60)
print(f"Charts 22-26 saved to {CHARTS_DIR}")
