import pandas as pd
import os
from src.metrics_calculator import ECommerceMetrics

def main():
    print("Loading data files...")
    # Read the generated CSV files
    try:
        amazon = pd.read_csv('data/amazon_sales.csv')
        nykaa = pd.read_csv('data/nykaa_sales.csv')
        purplle = pd.read_csv('data/purplle_sales.csv')
    except FileNotFoundError:
        print("Error: CSV data files not found. Run src/data_loader.py first!")
        return

    # Combine all platforms into one DataFrame
    all_data = pd.concat([amazon, nykaa, purplle], ignore_index=True)
    
    # Initialize the calculator
    calculator = ECommerceMetrics(all_data)
    
    print("\n=== E-COMMERCE PLATFORM METRICS SUMMARY ===")
    
    # Calculate and display metrics for each platform
    platforms = ['Amazon', 'Nykaa', 'Purplle']
    summary_data = []
    
    for platform in platforms:
        metrics = calculator.calculate_metrics(platform)
        summary_data.append({"Platform": platform, **metrics})
        
        # Format output string matching the project specs
        output_str = (
            f"{platform.upper()} - ROAS: {metrics['ROAS']} | "
            f"CAC: {metrics['CAC']} | "
            f"Conv Rate: {metrics['Conv Rate']} | "
            f"AOV: {metrics['AOV']} | "
            f"OTIF: {metrics['OTIF']} | "
            f"Inv Turnover: {metrics['Inv Turnover']}"
        )
        print(output_str)

    # Save summary matrix to outputs/ directory
    os.makedirs('outputs', exist_ok=True)
    summary_df = pd.DataFrame(summary_data)
    summary_df.to_csv('outputs/metrics_summary.csv', index=False)
    print("\nMetrics summarized and saved to outputs/metrics_summary.csv!")

if __name__ == "__main__":
    main()