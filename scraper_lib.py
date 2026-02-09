#!/usr/bin/env python3
"""
Bay Smokes Bulk Product Scraper
Direct implementation using available tools
"""

import json
import re
import os
from urllib.parse import urljoin

def extract_products_from_html(html_content, base_url):
    """Extract product URLs and basic info from collection page HTML"""
    products = []
    
    # Find all product links
    # Pattern for href="/products/..."
    pattern = r'href="(/products/[^"]+)"[^>]*>\s*<[^>]*>\s*<img[^>]*alt="([^"]*)"'
    matches = re.findall(pattern, html_content, re.IGNORECASE | re.DOTALL)
    
    seen = set()
    for match in matches:
        url_path, alt_text = match
        full_url = urljoin(base_url, url_path)
        full_url = full_url.split('?')[0]
        
        if full_url not in seen:
            seen.add(full_url)
            products.append({
                'url': full_url,
                'name': alt_text.strip()
            })
    
    return products


def extract_product_details(html_content, product_url):
    """Extract detailed product information from product page HTML"""
    base_url = "https://bulk.baysmokes.com"
    
    data = {
        "product_url": product_url,
        "product_name": None,
        "pound_price": None,
        "main_image_url": None,
        "video_url": None,
        "coa_link": None,
        "type_category": None
    }
    
    # Extract product name
    # Try JSON-LD first
    jsonld_pattern = r'<script type="application/ld\+json">(.*?)</script>'
    jsonld_matches = re.findall(jsonld_pattern, html_content, re.DOTALL)
    
    for jsonld in jsonld_matches:
        try:
            import json
            ld_data = json.loads(jsonld)
            if isinstance(ld_data, dict) and ld_data.get('@type') == 'Product':
                data['product_name'] = ld_data.get('name', '')
                if 'image' in ld_data:
                    img = ld_data['image']
                    if isinstance(img, list):
                        data['main_image_url'] = img[0]
                    elif isinstance(img, str):
                        data['main_image_url'] = img
                if 'offers' in ld_data and ld_data['offers']:
                    offers = ld_data['offers']
                    if isinstance(offers, list):
                        price = offers[0].get('price')
                    else:
                        price = offers.get('price')
                    if price:
                        data['pound_price'] = f"${price}"
                break
        except:
            pass
    
    # Fallback: Extract from title tag
    if not data['product_name']:
        title_match = re.search(r'<title>(.*?)</title>', html_content, re.IGNORECASE | re.DOTALL)
        if title_match:
            title = title_match.group(1).strip()
            data['product_name'] = title.split('–')[0].strip() if '–' in title else title
    
    # Fallback: Extract from h1
    if not data['product_name']:
        h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', html_content, re.IGNORECASE | re.DOTALL)
        if h1_match:
            h1_text = re.sub(r'<[^>]+>', '', h1_match.group(1)).strip()
            data['product_name'] = h1_text
    
    # Extract price - look for pound variant specifically
    # Look for variant data in JavaScript
    variant_pattern = r'"name"\s*:\s*"([^"]*(?:[Ll][Bb]|[Pp]ound)[^"]*)"[^}]*"price"\s*:\s*([\d.]+)'
    variant_match = re.search(variant_pattern, html_content)
    if variant_match:
        data['pound_price'] = f"${variant_match.group(2)}"
    
    # Look for price in HTML
    if not data['pound_price']:
        price_patterns = [
            r'class="[^"]*price[^"]*"[^>]*>\s*\$([\d,]+\.\d{2})',
            r'\$([\d,]+\.\d{2})',
        ]
        for pattern in price_patterns:
            price_match = re.search(pattern, html_content)
            if price_match:
                data['pound_price'] = f"${price_match.group(1)}"
                break
    
    # Extract image
    if not data['main_image_url']:
        img_patterns = [
            r'<meta property="og:image" content="([^"]+)"',
            r'data-zoom-src="([^"]+)"',
            r'<img[^>]*class="[^"]*product-featured-media[^"]*"[^>]*src="([^"]+)"',
            r'<img[^>]*class="[^"]*product__media[^"]*"[^>]*src="([^"]+)"',
        ]
        for pattern in img_patterns:
            img_match = re.search(pattern, html_content, re.IGNORECASE)
            if img_match:
                img_url = img_match.group(1)
                if img_url.startswith('//'):
                    img_url = 'https:' + img_url
                elif img_url.startswith('/'):
                    img_url = urljoin(base_url, img_url)
                data['main_image_url'] = img_url
                break
    
    # Extract video
    video_patterns = [
        r'<video[^>]*src="([^"]+)"',
        r'<source[^>]*src="([^"]+\.mp4)"',
        r'iframe[^>]*src="([^"]*(?:youtube|vimeo)[^"]*)"',
    ]
    for pattern in video_patterns:
        video_match = re.search(pattern, html_content, re.IGNORECASE)
        if video_match:
            data['video_url'] = video_match.group(1)
            break
    
    # Extract COA link
    coa_patterns = [
        r'href="([^"]*coa[^"]*)"',
        r'href="([^"]*lab[^"]*test[^"]*)"',
        r'href="([^"]*certificate[^"]*)"',
    ]
    for pattern in coa_patterns:
        coa_match = re.search(pattern, html_content, re.IGNORECASE)
        if coa_match:
            coa_url = coa_match.group(1)
            if coa_url.startswith('/'):
                coa_url = urljoin(base_url, coa_url)
            data['coa_link'] = coa_url
            break
    
    # Extract type/category from name
    if data['product_name']:
        type_match = re.search(r'\((Indica|Sativa|Hybrid)[^)]*\)', 
                               data['product_name'], re.IGNORECASE)
        if type_match:
            data['type_category'] = type_match.group(1).capitalize()
    
    return data


if __name__ == "__main__":
    print("This script provides helper functions for scraping.")
    print("Use scrape_all.py for the full implementation.")
