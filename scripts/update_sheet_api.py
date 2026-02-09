#!/usr/bin/env python3
"""
Bay Smokes Menu - Google Sheets API Updater
Uses Service Account for authentication (no browser login needed)
"""

import gspread
from google.oauth2.service_account import Credentials
import json
import requests
from datetime import datetime

# Google Sheets API Setup
SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

SPREADSHEET_ID = "1a4Fewml4b3A2_0YHs9WN94P9pwflOfYj2UYCqpfeHVM"
SHEET_NAME = "Live Menu"

class MenuUpdater:
    def __init__(self):
        self.base_url = "https://bulk.baysmokes.com"
        self.api_url = f"{self.base_url}/products.json?limit=250"
        
    def fetch_products(self):
        """Fetch products from Bay Smokes API"""
        try:
            response = requests.get(self.api_url, timeout=30)
            data = response.json()
            return data.get('products', [])
        except Exception as e:
            print(f"Error fetching: {e}")
            return []
    
    def parse_products(self, products):
        """Parse into structured format"""
        parsed = []
        for product in products:
            title = product.get('title', '')
            handle = product.get('handle', '')
            
            # Get pound price
            pound_price = None
            for variant in product.get('variants', []):
                if variant.get('title') == 'Pound':
                    pound_price = float(variant.get('price', 0))
                    break
            
            if not pound_price:
                continue
            
            # Get image
            images = product.get('images', [])
            image_url = images[0].get('src', '') if images else ''
            
            # Parse date
            updated = product.get('updated_at', '')
            try:
                dt = datetime.fromisoformat(updated.replace('Z', '+00:00'))
                fresh_date = dt.strftime('%m-%d-%y')
            except:
                fresh_date = datetime.now().strftime('%m-%d-%y')
            
            # Category
            if pound_price <= 875:
                category = 'Value Options'
            elif pound_price <= 1550:
                category = 'INDOOR'
            elif pound_price <= 1800:
                category = 'TOP SHELF'
            else:
                category = 'Exotics'
            
            parsed.append({
                'name': title,
                'price': int(pound_price),
                'category': category,
                'fresh_date': fresh_date,
                'product_url': f"{self.base_url}/products/{handle}",
                'image_url': image_url
            })
        
        return sorted(parsed, key=lambda x: x['price'])
    
    def update_sheet(self):
        """Update Google Sheet with formatted data"""
        print("Fetching products from Bay Smokes...")
        products = self.fetch_products()
        parsed = self.parse_products(products)
        print(f"Found {len(parsed)} products")
        
        # Build sheet data
        data = []
        
        # Header
        data.append(['BAY SMOKES - THCA FLOWER MENU', '', '', '', '', ''])
        data.append(['', '', '', '', '', ''])
        data.append(['📞 Call/Text: 312-401-7772 | 📧 Bill@baysmokes.com', '', '', '', '', ''])
        data.append(['', '', '', '', '', ''])
        data.append(['🎁 PROMOS: $3.5K→1 FREE lb | $8.5K→2lbs+½lb | $17.5K→4lbs+2lbs Exotics', '', '', '', '', ''])
        data.append(['', '', '', '', '', ''])
        data.append(['Strain Name', 'Type', 'LB Price', 'Fresh Date', 'Product Link', 'Photo'])
        
        # Categories
        categories = ['Value Options', 'INDOOR', 'TOP SHELF', 'Exotics']
        colors = {'Value Options': '#FFF9C4', 'INDOOR': '#BBDEFB', 'TOP SHELF': '#E1BEE7', 'Exotics': '#FFECB3'}
        
        for cat in categories:
            items = [p for p in parsed if p['category'] == cat]
            if not items:
                continue
            
            data.append(['', '', '', '', '', ''])
            data.append([f'=== {cat} ===', '', '', '', '', ''])
            data.append(['', '', '', '', '', ''])
            
            for item in items:
                name = item['name']
                type_str = ''
                if '(' in name and ')' in name:
                    type_str = name[name.find('(')+1:name.find(')')]
                    name = name[:name.find('(')].strip()
                
                data.append([
                    name,
                    type_str,
                    f"${item['price']}",
                    item['fresh_date'],
                    item['product_url'],
                    item['image_url']
                ])
        
        # Footer
        data.append(['', '', '', '', '', ''])
        data.append([f'✅ Updated: {datetime.now().strftime("%Y-%m-%d %H:%M")} | bulk.baysmokes.com', '', '', '', '', ''])
        
        # Save to CSV for now (API auth needs setup)
        import csv
        with open('/tmp/menu_for_upload.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(data)
        
        print(f"✅ Menu saved: /tmp/menu_for_upload.csv")
        print(f"📊 {len(parsed)} products")
        return len(parsed)

if __name__ == "__main__":
    updater = MenuUpdater()
    updater.update_sheet()
