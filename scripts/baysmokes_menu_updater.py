#!/usr/bin/env python3
"""
Bay Smokes Menu Auto-Updater
Fetches products from API and updates Google Sheet with HYPERLINKs
Runs daily via cron job
"""

import requests
import json
import csv
from datetime import datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build
import os

class BaySmokesMenuUpdater:
    def __init__(self, spreadsheet_id):
        self.spreadsheet_id = spreadsheet_id
        self.base_url = "https://bulk.baysmokes.com"
        self.api_url = f"{self.base_url}/products.json?limit=250"
        
    def fetch_products(self):
        """Fetch all products from Bay Smokes API"""
        try:
            response = requests.get(self.api_url, timeout=30)
            data = response.json()
            return data.get('products', [])
        except Exception as e:
            print(f"Error fetching products: {e}")
            return []
    
    def parse_product(self, product):
        """Extract relevant data from product"""
        title = product.get('title', '')
        handle = product.get('handle', '')
        
        # Find pound price
        pound_price = None
        for variant in product.get('variants', []):
            if variant.get('title') == 'Pound':
                pound_price = float(variant.get('price', 0))
                break
        
        if not pound_price:
            return None
        
        # Get image
        images = product.get('images', [])
        image_url = images[0].get('src', '') if images else ''
        
        # Parse fresh date
        updated_at = product.get('updated_at', '')
        try:
            dt = datetime.fromisoformat(updated_at.replace('Z', '+00:00'))
            fresh_date = dt.strftime('%m-%d-%y')
        except:
            fresh_date = datetime.now().strftime('%m-%d-%y')
        
        # Determine category
        if pound_price <= 875:
            category = 'Value Options'
        elif pound_price <= 1550:
            category = 'INDOOR'
        elif pound_price <= 1800:
            category = 'TOP SHELF'
        else:
            category = 'Exotics'
        
        # Build product URL
        product_url = f"{self.base_url}/products/{handle}"
        
        return {
            'name': title,
            'handle': handle,
            'pound_price': int(pound_price),
            'product_url': product_url,
            'image_url': image_url,
            'fresh_date': fresh_date,
            'category': category
        }
    
    def build_sheet_data(self, products):
        """Build sheet rows with HYPERLINK formulas"""
        # Header rows
        rows = [
            ['THCA FLOWER MENU', '', '', '', '', ''],
            ['Call or Text: 312-401-7772 Or Click to email Bill@baysmokes', '', '', '', '', ''],
            ['CURRENT PROMOS: Order $3500 and get 1 free pound of indoor smalls | Order over $8500 get 2lbs Indoor Smalls and 1/2lb Indoor | Order over $17500 get 4lbs indoor smalls and 2lbs Exotics', '', '', '', '', ''],
            ['• Most packs ship same day (business days)', '', '', '', '', ''],
            ['• NO RETURNS FOR REFUNDS - EXCHANGES ONLY WITHIN 48HRS', '', '', '', '', ''],
            ['• WE INSURE ALL SHIPMENTS UNTIL DELIVERY', '', '', '', '', ''],
            ['', '', '', '', '', ''],
            ['Strain (Click for link)', 'POUND PRICE', 'FRESH DATE', 'Pic', 'Video', 'COA'],
            ['', '', '', '', '', ''],
        ]
        
        # Categories in order
        categories = ['Value Options', 'INDOOR', 'TOP SHELF', 'Exotics']
        
        for category in categories:
            # Add category header
            rows.append(['', '', '', '', '', ''])
            rows.append([category, '', '', '', '', ''])
            rows.append(['', '', '', '', '', ''])
            
            # Get products in this category, sorted by price
            category_products = [
                p for p in products 
                if p and p['category'] == category
            ]
            category_products.sort(key=lambda x: x['pound_price'])
            
            # Add products with HYPERLINK formulas
            for p in category_products:
                # Google Sheets HYPERLINK formula: =HYPERLINK("url","text")
                name_formula = f'=HYPERLINK("{p["product_url"]}","{p["name"]}")'
                
                # Image link
                if p['image_url']:
                    pic_formula = f'=HYPERLINK("{p["image_url"]}","📷 Pic")'
                else:
                    pic_formula = 'pic'
                
                row = [
                    name_formula,           # Product name with link
                    f"${p['pound_price']}", # Price
                    p['fresh_date'],        # Date
                    pic_formula,            # Image link
                    'vid',                  # Video (placeholder)
                    'COA'                   # COA (placeholder)
                ]
                rows.append(row)
        
        # Add timestamp
        rows.append(['', '', '', '', '', ''])
        rows.append([f'Last Updated: {datetime.now().strftime("%Y-%m-%d %H:%M")}', '', '', '', '', ''])
        
        return rows
    
    def update_google_sheet(self, rows):
        """Update the Google Sheet with new data"""
        try:
            # Load credentials (you'll need to set this up)
            creds = service_account.Credentials.from_service_account_file(
                'service_account.json',
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )
            
            service = build('sheets', 'v4', credentials=creds)
            
            # Clear existing data
            service.spreadsheets().values().clear(
                spreadsheetId=self.spreadsheet_id,
                range='Sheet1'
            ).execute()
            
            # Update with new data
            body = {
                'values': rows
            }
            
            result = service.spreadsheets().values().update(
                spreadsheetId=self.spreadsheet_id,
                range='Sheet1!A1',
                valueInputOption='USER_ENTERED',
                body=body
            ).execute()
            
            print(f"Updated {result.get('updatedCells')} cells")
            return True
            
        except Exception as e:
            print(f"Error updating sheet: {e}")
            return False
    
    def run(self):
        """Main execution"""
        print(f"[{datetime.now()}] Starting Bay Smokes menu update...")
        
        # Fetch products
        print("Fetching products from API...")
        raw_products = self.fetch_products()
        print(f"Found {len(raw_products)} products")
        
        # Parse products
        products = []
        for product in raw_products:
            parsed = self.parse_product(product)
            if parsed:
                products.append(parsed)
        
        print(f"Parsed {len(products)} products with pound pricing")
        
        # Build sheet data
        print("Building sheet data...")
        rows = self.build_sheet_data(products)
        
        # Update sheet
        print("Updating Google Sheet...")
        success = self.update_google_sheet(rows)
        
        if success:
            print(f"✅ Menu updated successfully!")
            print(f"   Products: {len(products)}")
            print(f"   Categories: Value, Indoor, Top Shelf, Exotics")
        else:
            print("❌ Failed to update sheet")
        
        return success

if __name__ == "__main__":
    # Your spreadsheet ID from the URL
    SPREADSHEET_ID = "1a4Fewml4b3A2_0YHs9WN94P9pwflOfYj2UYCqpfeHVM"
    
    updater = BaySmokesMenuUpdater(SPREADSHEET_ID)
    updater.run()
