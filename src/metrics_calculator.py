import pandas as pd

class ECommerceMetrics:
    def __init__(self, dataframe):
        self.df = dataframe

    def calculate_metrics(self, platform):
        # Filter data for the specific platform
        pdf = self.df[self.df['platform'].str.lower() == platform.lower()]
        
        if pdf.empty:
            return None
            
        # Aggregate totals for formula calculations
        total_revenue = pdf['revenue'].sum()
        total_spend = pdf['ad_spend'].sum()
        total_orders = pdf['orders'].sum()
        total_sessions = pdf['sessions'].sum()
        total_returns = pdf['returns'].sum()
        total_otif_orders = pdf['otif_orders'].sum()
        total_beg_inv = pdf['beginning_inventory'].sum()
        
        # Calculate average inventory for turnover formula
        avg_inventory = (pdf['beginning_inventory'] + pdf['ending_inventory']).sum() / 2

        # Core Metrics Formulas
        roas = total_revenue / total_spend if total_spend > 0 else 0
        cac = total_spend / total_orders if total_orders > 0 else 0
        conversion_rate = (total_orders / total_sessions) * 100 if total_sessions > 0 else 0
        aov = total_revenue / total_orders if total_orders > 0 else 0
        sell_through = (total_orders / total_beg_inv) * 100 if total_beg_inv > 0 else 0
        return_rate = (total_returns / total_orders) * 100 if total_orders > 0 else 0
        otif_rate = (total_otif_orders / total_orders) * 100 if total_orders > 0 else 0
        inventory_turnover = total_orders / avg_inventory if avg_inventory > 0 else 0

        return {
            "ROAS": f"{roas:.1f}x",
            "CAC": f"₹{cac:.0f}",
            "Conv Rate": f"{conversion_rate:.1f}%",
            "AOV": f"₹{aov:.0f}",
            "Sell-Through": f"{sell_through:.1f}%",
            "Return Rate": f"{return_rate:.1f}%",
            "OTIF": f"{otif_rate:.1f}%",
            "Inv Turnover": f"{inventory_turnover:.1f}x"
        }