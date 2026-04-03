"""
Electric Vehicle Market Analysis — Complete EDA
Author: Ankush Kumar Jaiswal
Dataset: 150K+ EV registrations across the US (Kaggle)
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings, os

warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams.update({'figure.figsize': (14, 7), 'font.size': 11,
                     'axes.titlesize': 14, 'axes.titleweight': 'bold'})
os.makedirs('../images', exist_ok=True)

C = ['#3498DB','#E74C3C','#2ECC71','#F39C12','#9B59B6',
     '#1ABC9C','#E67E22','#34495E','#16A085','#C0392B']

df = pd.read_csv('../data/Electric_Vehicle_Population_Data.csv', low_memory=False)
print(f"Dataset: {len(df):,} vehicles, {len(df.columns)} features")

# Clean
df['EV Type Short'] = df['Electric Vehicle Type'].map({
    'Battery Electric Vehicle (BEV)': 'BEV',
    'Plug-in Hybrid Electric Vehicle (PHEV)': 'PHEV'
})
df['CAFV Short'] = df['Clean Alternative Fuel Vehicle (CAFV) Eligibility'].apply(
    lambda x: 'Eligible' if 'Eligible' in str(x) and 'Not' not in str(x) else
              ('Not Eligible' if 'Not eligible' in str(x) else 'Unknown'))

# ── CHART 1: Market Overview ──
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Electric Vehicle Market Overview — 150K+ Registrations', fontsize=18, fontweight='bold', y=1.02)

# 1a. BEV vs PHEV
ev_type = df['EV Type Short'].value_counts()
axes[0,0].pie(ev_type.values, labels=ev_type.index, autopct='%1.1f%%',
              colors=[C[0], C[1]], startangle=90, textprops={'fontsize':12, 'fontweight':'bold'},
              explode=[0.03, 0.03])
axes[0,0].set_title('BEV vs PHEV Distribution')

# 1b. Yearly Registration Trend
yearly = df.groupby('Model Year').size().reset_index(name='count')
yearly = yearly[(yearly['Model Year'] >= 2010) & (yearly['Model Year'] <= 2024)]
axes[0,1].fill_between(yearly['Model Year'], yearly['count'], alpha=0.3, color=C[0])
axes[0,1].plot(yearly['Model Year'], yearly['count'], 'o-', color=C[0], linewidth=2.5, markersize=6)
axes[0,1].set_title('EV Registrations by Model Year')
axes[0,1].set_xlabel('Model Year'); axes[0,1].set_ylabel('Number of Vehicles')
for x, y in zip(yearly['Model Year'], yearly['count']):
    if y > 5000:
        axes[0,1].annotate(f'{y:,}', (x, y), textcoords="offset points",
                           xytext=(0, 10), ha='center', fontsize=8)

# 1c. Top 10 Manufacturers
top_make = df['Make'].value_counts().head(10)
bars = axes[1,0].barh(top_make.index[::-1], top_make.values[::-1], color=C[:10], edgecolor='white')
axes[1,0].set_title('Top 10 EV Manufacturers')
axes[1,0].set_xlabel('Number of Registered Vehicles')
for bar, val in zip(bars, top_make.values[::-1]):
    axes[1,0].text(val + 300, bar.get_y() + bar.get_height()/2,
                   f'{val:,}', va='center', fontsize=9, fontweight='bold')

# 1d. CAFV Eligibility
cafv = df['CAFV Short'].value_counts()
axes[1,1].pie(cafv.values, labels=cafv.index, autopct='%1.1f%%',
              colors=[C[2], C[1], C[3]], startangle=90, textprops={'fontsize':11})
axes[1,1].set_title('Clean Alternative Fuel Vehicle Eligibility')

plt.tight_layout()
plt.savefig('../images/01_market_overview.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 01_market_overview.png")

# ── CHART 2: Tesla Dominance & Market Share ──
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Manufacturer Market Share & Tesla Dominance', fontsize=18, fontweight='bold', y=1.03)

# 2a. Market share pie (Top 5 + Others)
top5 = df['Make'].value_counts().head(5)
others = len(df) - top5.sum()
share = pd.concat([top5, pd.Series({'Others': others})])
axes[0].pie(share.values, labels=share.index, autopct='%1.1f%%',
            colors=C[:6], startangle=90, textprops={'fontsize':10})
axes[0].set_title('Market Share (Top 5 + Others)')

# 2b. Tesla vs Others — yearly trend
tesla_yearly = df[df['Make'] == 'TESLA'].groupby('Model Year').size()
other_yearly = df[df['Make'] != 'TESLA'].groupby('Model Year').size()
years = range(2015, 2025)
axes[1].bar([y - 0.2 for y in years],
            [tesla_yearly.get(y, 0) for y in years], 0.4,
            label='Tesla', color=C[1], alpha=0.85)
axes[1].bar([y + 0.2 for y in years],
            [other_yearly.get(y, 0) for y in years], 0.4,
            label='All Others', color=C[0], alpha=0.85)
axes[1].set_title('Tesla vs All Others — Yearly Registrations')
axes[1].set_xlabel('Model Year'); axes[1].set_ylabel('Vehicles')
axes[1].legend(fontsize=11)

plt.tight_layout()
plt.savefig('../images/02_manufacturer_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 02_manufacturer_analysis.png")

# ── CHART 3: Electric Range Analysis ──
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Electric Range — Technology Progress & Comparison', fontsize=18, fontweight='bold', y=1.03)

df_range = df[df['Electric Range'] > 0].copy()

# 3a. Range distribution BEV vs PHEV
bev_range = df_range[df_range['EV Type Short'] == 'BEV']['Electric Range']
phev_range = df_range[df_range['EV Type Short'] == 'PHEV']['Electric Range']
axes[0].hist(bev_range, bins=40, alpha=0.7, color=C[0], label=f'BEV (Median: {bev_range.median():.0f} mi)', edgecolor='white')
axes[0].hist(phev_range, bins=40, alpha=0.7, color=C[1], label=f'PHEV (Median: {phev_range.median():.0f} mi)', edgecolor='white')
axes[0].set_title('Electric Range: BEV vs PHEV')
axes[0].set_xlabel('Electric Range (miles)'); axes[0].set_ylabel('Count')
axes[0].legend(fontsize=10)

# 3b. Avg range by year (progress over time)
avg_range_yr = df_range[df_range['Model Year'] >= 2011].groupby('Model Year')['Electric Range'].mean()
axes[1].plot(avg_range_yr.index, avg_range_yr.values, 'o-', color=C[2], linewidth=2.5, markersize=7)
axes[1].fill_between(avg_range_yr.index, avg_range_yr.values, alpha=0.2, color=C[2])
axes[1].set_title('Average Electric Range Over Time')
axes[1].set_xlabel('Model Year'); axes[1].set_ylabel('Avg Electric Range (miles)')
for x, y in zip(avg_range_yr.index, avg_range_yr.values):
    if x >= 2015 and x % 2 == 0:
        axes[1].annotate(f'{y:.0f}', (x, y), textcoords="offset points",
                         xytext=(0, 12), ha='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/03_range_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 03_range_analysis.png")

# ── CHART 4: Geographic Distribution ──
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Geographic Distribution of EV Registrations', fontsize=18, fontweight='bold', y=1.03)

# 4a. Top 10 Cities
top_city = df['City'].value_counts().head(10)
bars = axes[0].barh(top_city.index[::-1], top_city.values[::-1], color=C[0], alpha=0.85)
axes[0].set_title('Top 10 Cities by EV Registrations')
axes[0].set_xlabel('Number of Vehicles')
for bar, val in zip(bars, top_city.values[::-1]):
    axes[0].text(val + 100, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=9, fontweight='bold')

# 4b. Top 10 Counties
top_county = df['County'].value_counts().head(10)
bars = axes[1].barh(top_county.index[::-1], top_county.values[::-1], color=C[4], alpha=0.85)
axes[1].set_title('Top 10 Counties by EV Registrations')
axes[1].set_xlabel('Number of Vehicles')
for bar, val in zip(bars, top_county.values[::-1]):
    axes[1].text(val + 100, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/04_geographic_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 04_geographic_distribution.png")

# ── CHART 5: Top Models & Price Analysis ──
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Top EV Models & Pricing Insights', fontsize=18, fontweight='bold', y=1.03)

# 5a. Top 10 Models
top_model = df.groupby(['Make', 'Model']).size().sort_values(ascending=False).head(10)
labels = [f"{m[0]} {m[1]}" for m in top_model.index]
bars = axes[0].barh(labels[::-1], top_model.values[::-1], color=C[:10], edgecolor='white')
axes[0].set_title('Top 10 EV Models by Registration')
axes[0].set_xlabel('Number of Vehicles')
for bar, val in zip(bars, top_model.values[::-1]):
    axes[0].text(val + 100, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=9, fontweight='bold')

# 5b. MSRP Distribution (non-zero only)
df_price = df[df['Base MSRP'] > 0]['Base MSRP']
axes[1].hist(df_price, bins=50, color=C[3], edgecolor='white', alpha=0.85)
axes[1].axvline(df_price.median(), color=C[1], linestyle='--', linewidth=2,
                label=f'Median: ${df_price.median():,.0f}')
axes[1].set_title('Base MSRP Distribution (Non-Zero)')
axes[1].set_xlabel('Base MSRP ($)'); axes[1].set_ylabel('Count')
axes[1].legend(fontsize=11)

plt.tight_layout()
plt.savefig('../images/05_models_pricing.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 05_models_pricing.png")

# ── CHART 6: BEV vs PHEV Deep Comparison ──
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('BEV vs PHEV — Head-to-Head Comparison', fontsize=18, fontweight='bold', y=1.05)

# 6a. Count by year
for ev_type, color in [('BEV', C[0]), ('PHEV', C[1])]:
    yearly_type = df[df['EV Type Short'] == ev_type].groupby('Model Year').size()
    yearly_type = yearly_type[(yearly_type.index >= 2011)]
    axes[0].plot(yearly_type.index, yearly_type.values, 'o-', color=color, label=ev_type, linewidth=2)
axes[0].set_title('Yearly Registrations'); axes[0].legend(); axes[0].set_xlabel('Year'); axes[0].set_ylabel('Count')

# 6b. Avg Range
range_comp = df_range.groupby('EV Type Short')['Electric Range'].agg(['mean', 'median'])
x = np.arange(len(range_comp))
axes[1].bar(x - 0.15, range_comp['mean'], 0.3, label='Mean', color=C[0], alpha=0.85)
axes[1].bar(x + 0.15, range_comp['median'], 0.3, label='Median', color=C[1], alpha=0.85)
axes[1].set_xticks(x); axes[1].set_xticklabels(range_comp.index)
axes[1].set_title('Avg Electric Range'); axes[1].set_ylabel('Miles'); axes[1].legend()
for i, (m, md) in enumerate(zip(range_comp['mean'], range_comp['median'])):
    axes[1].text(i - 0.15, m + 2, f'{m:.0f}', ha='center', fontsize=9, fontweight='bold')
    axes[1].text(i + 0.15, md + 2, f'{md:.0f}', ha='center', fontsize=9, fontweight='bold')

# 6c. CAFV eligibility by type
cafv_by_type = pd.crosstab(df['EV Type Short'], df['CAFV Short'], normalize='index') * 100
cafv_by_type.plot(kind='bar', ax=axes[2], color=[C[2], C[1], C[3]], edgecolor='white', rot=0)
axes[2].set_title('CAFV Eligibility by Type'); axes[2].set_ylabel('% of Vehicles')
axes[2].legend(fontsize=9)

plt.tight_layout()
plt.savefig('../images/06_bev_vs_phev.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 06_bev_vs_phev.png")

# ── KEY STATS ──
print("\n" + "="*50)
print("KEY STATS")
print("="*50)
print(f"Total Vehicles: {len(df):,}")
print(f"BEVs: {(df['EV Type Short']=='BEV').sum():,} ({(df['EV Type Short']=='BEV').mean()*100:.1f}%)")
print(f"PHEVs: {(df['EV Type Short']=='PHEV').sum():,}")
print(f"Unique Makes: {df['Make'].nunique()}")
print(f"Unique Models: {df['Model'].nunique()}")
print(f"Top Make: {df['Make'].value_counts().index[0]} ({df['Make'].value_counts().values[0]:,})")
print(f"Avg Range (BEV): {bev_range.mean():.0f} miles")
print(f"CAFV Eligible: {(df['CAFV Short']=='Eligible').mean()*100:.1f}%")
print("="*50)
print("\n[ALL DONE] 6 charts saved to ../images/")
