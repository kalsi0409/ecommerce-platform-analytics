import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(platform, base_sessions, cvr, aov, ad_spend, return_rate, otif):
    np.random.seed(42) # For reproducible results
    start_date = datetime(2026, 3, 1)
    
    data = []
    for i in range(90):
        current_date = start_date + timedelta(days=i)
        
        # Add slight daily randomization to metrics
        sessions = int(base_sessions * np.random.uniform(0.9, 1.1))
        clicks = int(sessions * np.random.uniform(0.8, 0.95))
        impressions = clicks * 20
        spend = ad_spend * np.random.uniform(0.85, 1.15)
        
        # Calculate orders based on conversion rate
        orders = int(sessions * cvr * np.random.uniform(0.9, 1.1))
        revenue = orders * aov * np.random.uniform(0.95, 1.05)
        
        # Returns and Logistics
        returns = int(orders * return_rate * np.random.uniform(0.8, 1.2))
        otif_orders = int(orders * otif * np.random.uniform(0.98, 1.01))
        
        # Inventory metrics
        beginning_inventory = int(orders * np.random.uniform(1.5, 3.0))
        ending_inventory = max(0, beginning_inventory - orders)
        
        data.append({
            'date': current_date.strftime('%Y-%m-%d'),
            'platform': platform,
            'impressions': impressions,
            'clicks': clicks,
            'sessions': sessions,
            'orders': orders,
            'revenue': round(revenue, 2),
            'ad_spend': round(spend, 2),
            'returns': returns,
            'otif_orders': min(otif_orders, orders),
            'beginning_inventory': beginning_inventory,
            'ending_inventory': ending_inventory
        })
        
    return pd.DataFrame(data)

# Generate data reflecting the plan's insights narrative
nykaa_df = generate_synthetic_data('Nykaa', base_sessions=12000, cvr=0.018, aov=3200, ad_spend=25000, return_rate=0.058, otif=0.965)
amazon_df = generate_synthetic_data('Amazon', base_sessions=25000, cvr=0.015, aov=2800, ad_spend=65000, return_rate=0.042, otif=0.942)
purplle_df = generate_synthetic_data('Purplle', base_sessions=8000, cvr=0.022, aov=3500, ad_spend=12000, return_rate=0.061, otif=0.921)

# Save to data/ directory
nykaa_df.to_csv('data/nykaa_sales.csv', index=False)
amazon_df.to_csv('data/amazon_sales.csv', index=False)
purplle_df.to_csv('data/purplle_sales.csv', index=False)

print("Data successfully generated and saved to data/ folder!")