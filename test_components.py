#!/usr/bin/env python3
"""
Test script to check each component of the chatbot
"""

def test_embeddings():
    """Test if embeddings files exist and are loadable"""
    import os
    import numpy as np
    import json
    
    print("1. Testing embeddings...")
    
    # Check if files exist
    embeddings_file = "embeddings/embeddings.npy"
    metadata_file = "embeddings/metadata.json"
    
    if not os.path.exists(embeddings_file):
        print("❌ embeddings.npy not found. Run 'python chunk_and_embed.py' first.")
        return False
    
    if not os.path.exists(metadata_file):
        print("❌ metadata.json not found. Run 'python chunk_and_embed.py' first.")
        return False
    
    try:
        # Load embeddings
        embeddings = np.load(embeddings_file)
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
        
        print(f"✅ Embeddings loaded: {embeddings.shape}")
        print(f"✅ Metadata loaded: {len(metadata)} items")
        return True
        
    except Exception as e:
        print(f"❌ Error loading embeddings: {e}")
        return False

def test_retriever():
    """Test the retriever function"""
    print("\n2. Testing retriever...")
    
    try:
        from retriever import retrieve
        results = retrieve("hello", top_k=2)
        print(f"✅ Retriever working: Found {len(results)} results")
        return True
    except Exception as e:
        print(f"❌ Retriever error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_openai_key():
    """Test OpenAI API key"""
    print("\n3. Testing OpenAI API key...")
    
    try:
        import os
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            print("❌ No OPENAI_API_KEY found in .env file")
            return False
        
        if api_key.startswith("sk-"):
            print("✅ OpenAI API key format looks correct")
            return True
        else:
            print("❌ OpenAI API key doesn't start with 'sk-'")
            return False
            
    except Exception as e:
        print(f"❌ Error checking API key: {e}")
        return False

def test_chat_function():
    """Test the chat function"""
    print("\n4. Testing chat function...")
    
    try:
        from chat import get_chat_response
        response = get_chat_response("hello")
        print(f"✅ Chat function working: '{response[:50]}...'")
        return True
    except Exception as e:
        print(f"❌ Chat function error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("🔧 Testing Chatbot Components\n" + "="*40)
    
    tests = [
        test_embeddings,
        test_retriever, 
        test_openai_key,
        test_chat_function
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n📊 Results: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! Your chatbot should work.")
    else:
        print("⚠️  Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()