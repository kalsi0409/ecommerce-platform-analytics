import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set visual style
sns.set_theme(style="whitegrid")
os.makedirs('outputs', exist_ok=True)

# 1. Load Data
amazon = pd.read_csv('data/amazon_sales.csv')
nykaa = pd.read_csv('data/nykaa_sales.csv')
purplle = pd.read_csv('data/purplle_sales.csv')
all_data = pd.concat([amazon, nykaa, purplle], ignore_index=True)

# 2. Re-calculate clean numeric metrics for the Heatmap matrix
platforms = ['Amazon', 'Nykaa', 'Purplle']
matrix_data = {}

for p in platforms:
    pdf = all_data[all_data['platform'] == p]
    matrix_data[p] = {
        'ROAS (x)': pdf['revenue'].sum() / pdf['ad_spend'].sum(),
        'CAC (₹)': pdf['ad_spend'].sum() / pdf['orders'].sum(),
        'Conv Rate (%)': (pdf['orders'].sum() / pdf['sessions'].sum()) * 100,
        'AOV (₹)': pdf['revenue'].sum() / pdf['orders'].sum(),
        'Sell-Through (%)': (pdf['orders'].sum() / pdf['beginning_inventory'].sum()) * 100,
        'Return Rate (%)': (pdf['returns'].sum() / pdf['orders'].sum()) * 100,
        'OTIF (%)': (pdf['otif_orders'].sum() / pdf['orders'].sum()) * 100,
        'Inv Turnover (x)': pdf['orders'].sum() / ((pdf['beginning_inventory'] + pdf['ending_inventory']).sum() / 2)
    }

df_matrix = pd.DataFrame(matrix_data).T

# 3. Create the 8-Metric Performance Heatmap
plt.figure(figsize=(10, 5))
df_norm = (df_matrix - df_matrix.min()) / (df_matrix.max() - df_matrix.min())
sns.heatmap(df_norm, annot=df_matrix, fmt=".1f", cmap='RdYlGn', cbar=False, linewidths=1)
plt.title("E-Commerce Platform 8-Metric Performance Heatmap", fontsize=14, pad=15)
plt.ylabel("Platform")
plt.tight_layout()
plt.savefig('outputs/platform_comparison.png', dpi=300)
print("Saved platform_comparison.png successfully!")

# 4. Create the 90-Day Conversion Rate Trend Line
plt.figure(figsize=(12, 5))
for p in platforms:
    pdf = all_data[all_data['platform'] == p].copy()
    pdf['daily_conv'] = (pdf['orders'] / pdf['sessions']) * 100
    pdf['date'] = pd.to_datetime(pdf['date'])
    pdf = pdf.sort_values('date')
    plt.plot(pdf['date'], pdf['daily_conv'], label=p, linewidth=2)

plt.title("90-Day Conversion Rate Trends", fontsize=14)
plt.xlabel("Date")
plt.ylabel("Conversion Rate (%)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/conversion_trends.png', dpi=300)
print("Saved conversion_trends.png successfully!")