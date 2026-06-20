import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

class EComScraper:
    def __init__(self):
        self.url = "https://books.toscrape.com/catalogue/category/books/sequential-art_5/index.html"
        
    def scrape_products(self):
        print("🤖 Initializing BeautifulSoup Web Scraper...")
        response = requests.get(self.url)
        
        if response.status_code != 200:
            print(f"❌ Failed to fetch page. Status: {response.status_code}")
            return None
            
        soup = BeautifulSoup(response.text, 'html.parser')
        products = soup.find_all('article', class_='product_pod')
        
        scraped_data = []
        for prod in products:
            title = prod.h3.a['title']
            price_str = prod.find('p', class_='price_color').text
            price = float(price_str.replace('£', '').replace('Â', ''))
            
            rating_class = prod.find('p', class_='star-rating')['class'][1]
            rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
            rating = rating_map.get(rating_class, 0)
            
            scraped_data.append({
                'product_name': title,
                'scraped_price_inr': round(price * 95, 2), 
                'customer_rating': rating
            })
            
        df = pd.DataFrame(scraped_data)
        os.makedirs('data', exist_ok=True)
        df.to_csv('data/scraped_products.csv', index=False)
        print(f"✅ Successfully scraped {len(df)} products to data/scraped_products.csv")
        return df

if __name__ == "__main__":
    scraper = EComScraper()
    scraper.scrape_products()