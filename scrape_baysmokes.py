#!/usr/bin/env python3
"""
Bay Smokes Bulk Product Scraper
Uses browser automation via openclaw CLI
"""

import json
import re
import subprocess
import time
import os
from urllib.parse import urljoin

def run_command(cmd):
    """Run a shell command and return output"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr


def get_all_product_urls():
    """Navigate through all collection pages and extract product URLs"""
    base_url = "https://bulk.baysmokes.com"
    all_urls = set()
    
    # Start browser session
    print("Starting browser session...")
    run_command('openclaw browser open --target-url "https://bulk.baysmokes.com/collections/all" --target host')
    time.sleep(3)
    
    page_num = 1
    max_pages = 10
    
    while page_num <= max_pages:
        print(f"\n--- Processing page {page_num} ---")
        
        # Get snapshot
        output = run_command('openclaw browser snapshot --targetId BB6CDB9FAF68485E8EB02DDE01BE2613 --compact --refs aria')
        
        # Extract product URLs from snapshot
        # Look for pattern like: /url: /products/...
        pattern = r'/url:\s*(/products/[^\s\n]+)'
        matches = re.findall(pattern, output)
        
        page_urls = set()
        for match in matches:
            full_url = urljoin(base_url, match)
            full_url = full_url.split('?')[0]  # Remove query params
            if full_url not in all_urls:
                page_urls.add(full_url)
                all_urls.add(full_url)
        
        print(f"Found {len(page_urls)} new products on this page")
        
        # Check for next page
        if 'Next page' in output or f'page={page_num + 1}' in output:
            # Navigate to next page
            next_url = f"{base_url}/collections/all?page={page_num + 1}"
            print(f"Navigating to page {page_num + 1}...")
            run_command(f'openclaw browser navigate --targetId BB6CDB9FAF68485E8EB02DDE01BE2613 --target-url "{next_url}"')
            time.sleep(3)
            page_num += 1
        else:
            print("No more pages found")
            break
    
    return list(all_urls)


def scrape_product_page(product_url):
    """Scrape a single product page for all details"""
    print(f"Scraping: {product_url}")
    
    # Navigate to product page
    run_command(f'openclaw browser navigate --targetId BB6CDB9FAF68485E8EB02DDE01BE2613 --target-url "{product_url}"')
    time.sleep(2)
    
    # Get snapshot
    output = run_command('openclaw browser snapshot --targetId BB6CDB9FAF68485E8EB02DDE01BE2613 --compact --refs aria')
    
    product_data = {
        "product_url": product_url,
        "product_name": None,
        "pound_price": None,
        "main_image_url": None,
        "video_url": None,
        "coa_link": None,
        "type_category": None
    }
    
    # Extract product name from heading
    h1_match = re.search(r"heading\s+\"([^\"]+)\"\s+\[level=1\]", output)
    if h1_match:
        product_data["product_name"] = h1_match.group(1).strip()
    
    # Extract price - look for patterns with $
    price_match = re.search(r'\$([\d,]+\.\d{2})', output)
    if price_match:
        product_data["pound_price"] = f"${price_match.group(1)}"
    
    # Try to find pound-specific price in variant options
    variant_pattern = r'(\d+)\s*[Ll][Bb][^\$]*\$([\d,]+\.?\d*)'
    variant_match = re.search(variant_pattern, output)
    if variant_match:
        product_data["pound_price"] = f"${variant_match.group(2)}"
    
    # Extract image URL - look for shopify cdn images
    img_pattern = r'https://cdn\.shopify\.com/s/files/[^\s\n"]+'
    img_matches = re.findall(img_pattern, output)
    if img_matches:
        # Get the first/main image
        product_data["main_image_url"] = img_matches[0]
    
    # Extract type from product name
    if product_data["product_name"]:
        type_match = re.search(r'\((Indica|Sativa|Hybrid)[^)]*\)', 
                               product_data["product_name"], re.IGNORECASE)
        if type_match:
            product_data["type_category"] = type_match.group(1).capitalize()
    
    # COA link - look for lab test links
    if 'coa' in output.lower() or 'lab' in output.lower():
        coa_patterns = [
            r'(https://[^\s\n"]*coa[^\s\n"]*)',
            r'(https://[^\s\n"]*lab[^\s\n"]*test[^\s\n"]*)',
        ]
        for pattern in coa_patterns:
            coa_match = re.search(pattern, output, re.IGNORECASE)
            if coa_match:
                product_data["coa_link"] = coa_match.group(1)
                break
    
    print(f"  Name: {product_data['product_name']}")
    print(f"  Price: {product_data['pound_price']}")
    print(f"  Type: {product_data['type_category']}")
    
    return product_data


def scrape_baysmokes():
    """Main scraper function"""
    print("="*60)
    print("Bay Smokes Bulk Product Scraper")
    print("="*60)
    
    # Get all product URLs
    product_urls = get_all_product_urls()
    print(f"\nTotal unique products found: {len(product_urls)}")
    
    # Scrape each product
    all_products = []
    for idx, url in enumerate(product_urls, 1):
        print(f"\n[{idx}/{len(product_urls)}] ", end="")
        try:
            product = scrape_product_page(url)
            all_products.append(product)
        except Exception as e:
            print(f"Error: {e}")
        
        time.sleep(1)
    
    # Close browser
    run_command('openclaw browser stop')
    
    return all_products


def save_json(products, filepath):
    """Save products to JSON file"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Saved JSON to {filepath}")


def save_csv(products, filepath):
    """Save products to CSV with HYPERLINK formulas for Google Sheets"""
    import csv
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Header row
        writer.writerow(['Strain', 'POUND PRICE', 'FRESH DATE', 'Pic', 'Video', 'COA'])
        
        # Data rows with HYPERLINK formulas
        for product in products:
            name = product.get('product_name', '') or ''
            price = product.get('pound_price', '') or ''
            product_url = product.get('product_url', '') or ''
            image_url = product.get('main_image_url', '') or ''
            video_url = product.get('video_url', '') or ''
            coa_url = product.get('coa_link', '') or ''
            
            # Escape quotes in name for formula
            safe_name = name.replace('"', '""')
            
            # Create HYPERLINK formulas
            strain_cell = f'=HYPERLINK("{product_url}","{safe_name}")' if product_url and name else name
            pic_cell = f'=HYPERLINK("{image_url}","Pic")' if image_url else ''
            video_cell = f'=HYPERLINK("{video_url}","Video")' if video_url else ''
            coa_cell = f'=HYPERLINK("{coa_url}","COA")' if coa_url else ''
            
            writer.writerow([strain_cell, price, '', pic_cell, video_cell, coa_cell])
    
    print(f"✓ Saved CSV to {filepath}")


if __name__ == "__main__":
    products = scrape_baysmokes()
    
    print(f"\n{'='*60}")
    print(f"Scraped {len(products)} products successfully")
    print("="*60)
    
    # Save to files
    json_path = "/home/openclawuser/.openclaw/workspace/data/baysmokes_dynamic_links.json"
    csv_path = "/home/openclawuser/.openclaw/workspace/data/baysmokes_dynamic_menu.csv"
    
    save_json(products, json_path)
    save_csv(products, csv_path)
    
    print("\n✓ Scrape complete!")
