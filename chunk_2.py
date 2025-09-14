# chunk_and_embed.py
import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict
import re
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://onpalms.com/wp-json/wp/v2"

def clean_text(text: str) -> str:
    """Clean and normalize text"""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s.,!?()-]', '', text)
    return text.strip()

def chunk_text(text: str, chunk_size: int = 600, overlap: int = 100) -> List[str]:
    """Split text into overlapping chunks"""
    if not text or len(text) < chunk_size:
        return [text] if text else []
    
    chunks = []
    words = text.split()
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if chunk.strip():
            chunks.append(chunk)
    
    return chunks

def fetch_wp_content(endpoint: str) -> List[Dict]:
    """Fetch and clean content from WordPress REST API"""
    url = f"{BASE}/{endpoint}"
    response = requests.get(url, params={
        "per_page": 100,
        "_fields": "id,slug,modified,title,content.rendered,link"
    })
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data:
        # Strip HTML into plain text
        soup = BeautifulSoup(item["content"]["rendered"], "html.parser")
        text = clean_text(soup.get_text(" ", strip=True))

        results.append({
            "content": text,
            "source_file": f"{endpoint}_{item['id']}.json",  # synthetic file name
            "source_url": item["link"],
            "title": item["title"]["rendered"],
            "modified": item["modified"]
        })
    return results

def load_wp_data() -> List[Dict]:
    """Load all public pages and posts from WordPress"""
    pages = fetch_wp_content("pages")
    posts = fetch_wp_content("posts")
    print(f"Fetched {len(pages)} pages and {len(posts)} posts from WordPress")
    return pages + posts

def create_embeddings():
    """Create embeddings for WordPress data"""
    print("Loading sentence transformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Fetching WordPress data...")
    documents = load_wp_data()
    
    if not documents:
        print("No documents found from WordPress.")
        return
    
    print(f"Processing {len(documents)} documents...")
    
    # Create chunks and metadata
    all_chunks = []
    metadata = []
    
    for doc in documents:
        content = doc['content']
        chunks = chunk_text(content, chunk_size=600, overlap=100)
        
        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            metadata.append({
                'text': chunk,
                'source_file': doc['source_file'],
                'source_url': doc['source_url'],
                'chunk_id': i,
                'title': doc['title'],
                'modified': doc['modified']
            })
    
    print(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
    
    if not all_chunks:
        print("No text chunks created. Check your WordPress data.")
        return
    
    print("Generating embeddings...")
    
    # Generate embeddings in batches
    batch_size = 16
    embeddings = []
    
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i + batch_size]
        batch_embeddings = model.encode(batch, show_progress_bar=False)
        embeddings.extend(batch_embeddings)
        processed = min(i + batch_size, len(all_chunks))
        print(f"Processed {processed}/{len(all_chunks)} chunks")
    
    embeddings = np.array(embeddings)
    
    # Create embeddings directory if it doesn't exist
    os.makedirs("embeddings", exist_ok=True)
    
    # Save embeddings and metadata
    np.save("embeddings/embeddings.npy", embeddings)
    with open("embeddings/metadata.json", 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Saved {len(embeddings)} embeddings")
    print("Embedding creation complete!")

if __name__ == "__main__":
    start_time = time.time()
    create_embeddings()
    total_time = time.time() - start_time
    print(f"Total execution time: {total_time:.2f} seconds")
