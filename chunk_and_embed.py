# chunk_and_embed.py - OPTIMIZED FOR MULTIPLE FILES
import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict
import re
import time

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

def load_scraped_data() -> List[Dict]:
    """Load all scraped data from output folder"""
    documents = []
    output_dir = "output"
    
    if not os.path.exists(output_dir):
        print(f"Output directory '{output_dir}' not found. Please run scrape_site.py first.")
        return documents
    
    # Load all text files from output directory
    txt_files = [f for f in os.listdir(output_dir) if f.endswith('.txt')]
    
    if not txt_files:
        print("No text files found in output directory.")
        return documents
    
    print(f"Found {len(txt_files)} text files to process")
    
    for filename in txt_files:
        filepath = os.path.join(output_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if content.strip():
                # Extract URL from file content
                url_match = re.search(r'URL: (https?://[^\s]+)', content)
                url = url_match.group(1) if url_match else f"https://www.onpalms.com/{filename.replace('.txt', '')}"
                
                # Remove the URL line from content
                content = re.sub(r'URL: https?://[^\s]+\n\n', '', content)
                
                documents.append({
                    'content': clean_text(content),
                    'source_file': filename,
                    'source_url': url
                })
                print(f"📄 Loaded {filename}: {len(content)} characters")
        
        except Exception as e:
            print(f"Error reading {filename}: {e}")
    
    return documents

def create_embeddings():
    """Create embeddings for all scraped documents"""
    print("Loading sentence transformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Loading scraped data...")
    documents = load_scraped_data()
    
    if not documents:
        print("No documents found. Please run scrape_site.py first.")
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
                'chunk_id': i
            })
    
    print(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
    
    if not all_chunks:
        print("No text chunks created. Check your scraped data.")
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