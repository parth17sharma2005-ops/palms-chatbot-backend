#!/usr/bin/env python
# start_server.py - Development Server Startup Script

import os
import sys
from app_enhanced import create_app

def main():
    """Start the development server"""
    
    # Check for .env file
    if not os.path.exists('.env'):
        print("⚠️  No .env file found!")
        print("📝 Creating .env from template...")
        
        if os.path.exists('.env.example'):
            import shutil
            shutil.copy('.env.example', '.env')
            print("✅ .env file created from template")
            print("📝 Please edit .env file with your OpenAI API key before running again")
            return
        else:
            print("❌ No .env.example template found")
            print("📝 Please create .env file with: OPENAI_API_KEY=your_key_here")
            return
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    # Check for required environment variables
    openai_key = os.environ.get('OPENAI_API_KEY')
    if not openai_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        print("📝 Please add: OPENAI_API_KEY=your_key_here to .env")
        return
    
    # Get environment
    env = os.environ.get('FLASK_ENV', 'development')
    port = int(os.environ.get('PORT', 8000))
    host = '127.0.0.1' if env == 'development' else '0.0.0.0'
    
    print("🚀 Starting PALMS™ Chatbot Backend...")
    print(f"📍 Environment: {env}")
    print(f"🌐 Host: {host}:{port}")
    print(f"🔑 OpenAI API: {'✅ Configured' if openai_key else '❌ Missing'}")
    print("")
    print("📋 Available Endpoints:")
    print(f"  🏠 Home: http://{host}:{port}/")
    print(f"  💬 Chat: http://{host}:{port}/chat")
    print(f"  ❤️  Health: http://{host}:{port}/health")
    print(f"  📊 Leads: http://{host}:{port}/leads (requires API key)")
    print("")
    
    try:
        # Create and run the app
        app = create_app(env)
        
        if env == 'development':
            app.run(debug=True, host=host, port=port)
        else:
            # Use gunicorn for production
            print("🔧 For production, use: gunicorn app_enhanced:app")
            app.run(host=host, port=port)
            
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
