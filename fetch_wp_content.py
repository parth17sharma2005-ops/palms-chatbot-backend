import requests
from bs4 import BeautifulSoup

BASE = "https://onpalms.com/wp-json/wp/v2"

def fetch_content(endpoint):
    url = f"{BASE}/{endpoint}"
    response = requests.get(url, params={
        "per_page": 100,
        "_fields": "id,slug,modified,title,content.rendered"
    })
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data:
        # Clean HTML into plain text
        soup = BeautifulSoup(item["content"]["rendered"], "html.parser")
        text = soup.get_text(" ", strip=True)

        results.append({
            "id": item["id"],
            "slug": item["slug"],
            "modified": item["modified"],
            "title": item["title"]["rendered"],
            "content": text
        })
    return results

if __name__ == "__main__":
    pages = fetch_content("pages")
    posts = fetch_content("posts")

    print(f"Fetched {len(pages)} pages and {len(posts)} posts.")
    print(pages[0])  # Show first page as example
