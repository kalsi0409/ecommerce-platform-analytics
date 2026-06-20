import requests
import pandas as pd
import os

class MarketingAPIClient:
    def __init__(self):
        # Public placeholder REST API
        self.endpoint = "https://jsonplaceholder.typicode.com/todos"
        
    def fetch_ad_spend(self):
        print("🌐 Connecting to Marketing REST API using requests library...")
        response = requests.get(self.endpoint)
        
        if response.status_code != 200:
            print(f"❌ API Connection Failed. Status: {response.status_code}")
            return None
            
        raw_json = response.json()[:3] # Grab top 3 items to map to our 3 platforms
        platforms = ['Amazon', 'Nykaa', 'Purplle']
        
        api_data = []
        for idx, item in enumerate(raw_json):
            # Transform API JSON metrics into custom structured data
            api_data.append({
                'platform': platforms[idx],
                'api_ad_spend_baseline': float(item['id'] * 12500) 
            })
            
        df = pd.DataFrame(api_data)
        os.makedirs('data', exist_ok=True)
        df.to_csv('data/api_ad_spend.csv', index=False)
        print("✅ REST API data fetched and saved to data/api_ad_spend.csv")
        return df

if __name__ == "__main__":
    client = MarketingAPIClient()
    client.fetch_ad_spend()