# scrape_site.py - UPDATED FOR MULTIPLE PAGES
import requests
from bs4 import BeautifulSoup
import os
import time

def scrape_page(url, filename):
    try:
        # Send GET request with headers to avoid blocking
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        # Extract text from relevant tags
        texts = []
        for tag in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "div"]):
            line = tag.get_text(strip=True)
            if line and len(line) > 10:  # Filter out very short text
                texts.append(line)

        txt = "\n".join(texts)

        # Ensure output folder exists
        os.makedirs("output", exist_ok=True)

        # Save to file
        filepath = os.path.join("output", filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n\n")
            f.write(txt)

        print(f"✅ Saved: {filepath} ({len(txt)} characters)")
        return True

    except Exception as e:
        print(f"❌ Error scraping {url}: {e}")
        return False

def scrape_all_pages():
    """Scrape multiple pages from onpalms.com"""
    
    pages_to_scrape = [
        # Main pages
        ("https://www.onpalms.com/", "homepage.txt"),
        ("https://www.onpalms.com/what-is-warehouse-management-system/", "wms.txt"),
        ("https://www.onpalms.com/features/", "features.txt"),
        ("https://www.onpalms.com/clients/", "clients.txt"),
        ("https://www.onpalms.com/warehouse-management-system-architecture/", "architecture.txt"),
        ("https://www.onpalms.com/become-a-partner/", "partner.txt"),
        ("https://www.onpalms.com/reselling-partners/", "partner2.txt"),
        ("https://www.onpalms.com/technology-partners/", "partner3.txt"),
        ("https://www.onpalms.com/region-country/warehouse-management-software-middle-east/", "region1.txt"),
        ("https://www.onpalms.com/region-country/warehouse-management-software-in-africa/", "region2.txt"),
        ("https://www.onpalms.com/region-country/warehouse-management-software-usa/", "region3.txt"),
        # Product pages (if they exist)
        ("https://www.onpalms.com/case-studies/", "casestudy.txt"),
        ("https://www.onpalms.com/contact/", "contact.txt"),
        ("https://www.onpalms.com/products/palms-wms/", "product1.txt"),
        ("https://www.onpalms.com/products/palms-3pl/", "product2.txt"),
        ("https://www.onpalms.com/products/palms-cross-dock/", "product3.txt"),
        ("https://www.onpalms.com/products/palms-supplier-and-customer-portal/", "product4.txt"),
        ("https://www.onpalms.com/products/palms-warehouse-control-system/", "product5.txt"),
        ("https://www.onpalms.com/products/barcode-reader-scanning-software/", "product6.txt"),
        ("https://www.onpalms.com/products/palms-analytics/", "product7.txt"),
        ("https://www.onpalms.com/products/palms-light-systems/", "product8.txt"),
        ("https://www.onpalms.com/products/palms-agriculture-and-cold-storage-management-software/", "product9.txt"),
        
        
    ]

    successful_scrapes = 0
    
    for url, filename in pages_to_scrape:
        print(f"\n🌐 Scraping: {url}")
        if scrape_page(url, filename):
            successful_scrapes += 1
        time.sleep(2)  # Be polite - wait between requests
    
    print(f"\n📊 Completed: {successful_scrapes}/{len(pages_to_scrape)} pages scraped successfully")

if __name__ == "__main__":
    scrape_all_pages()