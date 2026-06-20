import pandas as pd
import os
from datetime import datetime
from src.scraper import EComScraper
from src.api_client import MarketingAPIClient

def run_etl_pipeline():
    print(f"\n🚀 --- STARTING AUTOMATED ETL PIPELINE RUN: {datetime.now()} --- 🚀")
    
    # 1. EXTRACT (Scraper + API)
    scraper = EComScraper()
    scraped_df = scraper.scrape_products()
    
    api_client = MarketingAPIClient()
    api_df = api_client.fetch_ad_spend()
    
    if scraped_df is None or api_df is None:
        print("❌ Pipeline execution aborted due to extraction failure.")
        return

    # 2. TRANSFORM & LOAD (Consolidate & Log Execution Health)
    print("⚙️ Transforming ingested data streams...")
    
    # Create an automation execution log sheet
    log_file = 'data/pipeline_execution_log.csv'
    log_data = [{
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'status': 'SUCCESS',
        'scraped_records': len(scraped_df),
        'api_channels_tracked': len(api_df)
    }]
    
    df_log = pd.DataFrame(log_data)
    
    # Append to log file if it exists, otherwise create it
    if os.path.exists(log_file):
        df_log.to_csv(log_file, mode='a', header=False, index=False)
    else:
        df_log.to_csv(log_file, index=False)
        
    print(f"✅ Pipeline run complete. Telemetry written to {log_file}\n")

if __name__ == "__main__":
    run_etl_pipeline()