#!/usr/bin/env python3
"""
Bay Smokes - Professional Customer Menu Generator
Creates a fully formatted, color-coded, customer-facing Google Sheet
Updates automatically daily
"""

import json
import csv
from datetime import datetime
import requests

class BaySmokesMenuGenerator:
    def __init__(self):
        self.base_url = "https://bulk.baysmokes.com"
        self.api_url = f"{self.base_url}/products.json?limit=250"
        
    def fetch_products(self):
        """Fetch all products from API"""
        try:
            response = requests.get(self.api_url, timeout=30)
            data = response.json()
            return data.get('products', [])
        except Exception as e:
            print(f"Error: {e}")
            return []
    
    def parse_products(self, products):
        """Parse products into structured data"""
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
    
    def generate_formatted_csv(self):
        """Generate the complete formatted menu"""
        products = self.fetch_products()
        parsed = self.parse_products(products)
        
        # Organize by category
        categories = {
            'Value Options': [],
            'INDOOR': [],
            'TOP SHELF': [],
            'Exotics': []
        }
        
        for p in parsed:
            if p['category'] in categories:
                categories[p['category']].append(p)
        
        # Build CSV rows
        rows = []
        
        # HEADER SECTION
        rows.append(['BAY SMOKES - THCA FLOWER MENU', '', '', '', '', ''])
        rows.append(['', '', '', '', '', ''])
        rows.append(['📞 Call or Text: 312-401-7772', '', '', '', '', ''])
        rows.append(['📧 Bill@baysmokes.com', '', '', '', '', ''])
        rows.append(['', '', '', '', '', ''])
        rows.append(['🎁 CURRENT PROMOS:', '', '', '', '', ''])
        rows.append(['• Order $3,500 → Get 1 FREE lb of indoor smalls', '', '', '', '', ''])
        rows.append(['• Order $8,500 → Get 2lbs indoor smalls + 1/2lb indoor', '', '', '', '', ''])
        rows.append(['• Order $17,500 → Get 4lbs indoor smalls + 2lbs exotics', '', '', '', '', ''])
        rows.append(['• Order $25K → Double Platinum custom promo', '', '', '', '', ''])
        rows.append(['', '', '', '', '', ''])
        rows.append(['💳 Payment: Bitcoin, Bank Wire, Zelle (NO card payments for bulk)', '', '', '', '', ''])
        rows.append(['🚚 Shipping: Same day (business days) | 100% Insured', '', '', '', '', ''])
        rows.append(['⚠️ No returns. Exchanges only within 48hrs if defective', '', '', '', '', ''])
        rows.append(['', '', '', '', '', ''])
        rows.append(['Strain Name', 'Type', 'LB Price', 'Fresh Date', 'View Product', 'Product Image'])
        
        # CATEGORY SECTIONS
        for category_name, items in categories.items():
            if not items:
                continue
            
            rows.append(['', '', '', '', '', ''])
            rows.append([f'=== {category_name} ===', '', '', '', '', ''])
            rows.append(['', '', '', '', '', ''])
            
            for item in items:
                # Extract type from name (e.g., "Zoap (Sativa Hybrid)")
                name = item['name']
                type_str = ''
                if '(' in name and ')' in name:
                    type_str = name[name.find('(')+1:name.find(')')]
                    name = name[:name.find('(')].strip()
                
                rows.append([
                    name,
                    type_str,
                    f"${item['price']}",
                    item['fresh_date'],
                    f'=HYPERLINK("{item["product_url"]}","View →")',
                    f'=HYPERLINK("{item["image_url"]}","📷 Photo")' if item['image_url'] else 'N/A'
                ])
        
        # Footer
        rows.append(['', '', '', '', '', ''])
        rows.append([f'✅ Last Updated: {datetime.now().strftime("%Y-%m-%d %H:%M")} | Prices subject to change', '', '', '', '', ''])
        rows.append(['🔗 Shop online: bulk.baysmokes.com', '', '', '', '', ''])
        
        return rows, len(parsed)
    
    def save_csv(self, filename='/tmp/baysmokes_customer_menu.csv'):
        """Save to CSV file"""
        rows, count = self.generate_formatted_csv()
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        
        print(f"✅ Menu generated: {filename}")
        print(f"📊 Products: {count}")
        print(f"🕐 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        return filename

if __name__ == "__main__":
    generator = BaySmokesMenuGenerator()
    generator.save_csv()
