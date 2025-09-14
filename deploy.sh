#!/bin/bash

# PALMS™ Chatbot Deployment Script
# This script helps deploy the PALMS™ chatbot to various platforms

echo "🚀 PALMS™ Chatbot Deployment Helper"
echo "=================================="

# Function to deploy to Heroku
deploy_to_heroku() {
    echo ""
    echo "📦 Deploying to Heroku..."
    
    # Check if Heroku CLI is installed
    if ! command -v heroku &> /dev/null; then
        echo "❌ Heroku CLI not found. Please install it first:"
        echo "   macOS: brew tap heroku/brew && brew install heroku"
        echo "   Other: https://devcenter.heroku.com/articles/heroku-cli"
        return 1
    fi
    
    # Get app name
    read -p "Enter your Heroku app name (e.g., palms-chatbot-api): " heroku_app_name
    
    if [ -z "$heroku_app_name" ]; then
        echo "❌ App name cannot be empty"
        return 1
    fi
    
    # Get OpenAI API key
    read -p "Enter your OpenAI API key: " openai_key
    
    if [ -z "$openai_key" ]; then
        echo "❌ OpenAI API key cannot be empty"
        return 1
    fi
    
    echo ""
    echo "🔧 Setting up Heroku deployment..."
    
    # Initialize git if not already initialized
    if [ ! -d ".git" ]; then
        git init
        git add .
        git commit -m "Initial commit for PALMS chatbot"
    fi
    
    # Create Heroku app
    echo "📝 Creating Heroku app: $heroku_app_name"
    heroku create "$heroku_app_name"
    
    # Set environment variables
    echo "🔐 Setting environment variables..."
    heroku config:set OPENAI_API_KEY="$openai_key" --app "$heroku_app_name"
    
    # Deploy
    echo "🚀 Deploying to Heroku..."
    git add .
    git commit -m "Deploy PALMS chatbot" || true
    git push heroku main || git push heroku master
    
    echo ""
    echo "✅ Deployment complete!"
    echo "🌐 Your API URL: https://$heroku_app_name.herokuapp.com"
    echo ""
    echo "🔧 Next steps:"
    echo "1. Test your API: curl https://$heroku_app_name.herokuapp.com/chat"
    echo "2. Update WordPress widget with API URL: https://$heroku_app_name.herokuapp.com"
    echo "3. Install WordPress plugin and configure settings"
}

# Function to show Railway deployment instructions
deploy_to_railway() {
    echo ""
    echo "🚄 Railway Deployment Instructions"
    echo "================================"
    echo ""
    echo "1. Install Railway CLI:"
    echo "   npm install -g @railway/cli"
    echo ""
    echo "2. Login and initialize:"
    echo "   railway login"
    echo "   railway init"
    echo ""
    echo "3. Set environment variables:"
    echo "   railway variables set OPENAI_API_KEY=your_api_key_here"
    echo ""
    echo "4. Deploy:"
    echo "   railway up"
    echo ""
    echo "📖 Full guide: https://docs.railway.app/deploy/deployments"
}

# Function to show DigitalOcean App Platform instructions
deploy_to_digitalocean() {
    echo ""
    echo "🌊 DigitalOcean App Platform Instructions"
    echo "======================================="
    echo ""
    echo "1. Create account at https://cloud.digitalocean.com"
    echo "2. Go to Apps section and create new app"
    echo "3. Connect your GitHub repository"
    echo "4. Configure build settings:"
    echo "   - Build Command: pip install -r requirements.txt"
    echo "   - Run Command: gunicorn app:app"
    echo "5. Set environment variables:"
    echo "   - OPENAI_API_KEY = your_api_key_here"
    echo "6. Deploy and get your app URL"
    echo ""
    echo "💰 Pricing: Starting at $5/month"
}

# Function to test local setup
test_local() {
    echo ""
    echo "🧪 Testing Local Setup..."
    
    # Check Python version
    python_version=$(python3 --version 2>/dev/null)
    if [ $? -eq 0 ]; then
        echo "✅ Python: $python_version"
    else
        echo "❌ Python 3 not found"
        return 1
    fi
    
    # Check if virtual environment exists
    if [ -d "venv" ] || [ -n "$VIRTUAL_ENV" ]; then
        echo "✅ Virtual environment detected"
    else
        echo "⚠️  No virtual environment detected"
        echo "   Run: python3 -m venv venv && source venv/bin/activate"
    fi
    
    # Check requirements
    if [ -f "requirements.txt" ]; then
        echo "✅ requirements.txt found"
    else
        echo "❌ requirements.txt not found"
    fi
    
    # Check main files
    for file in "app.py" "chat.py" "Procfile" "runtime.txt"; do
        if [ -f "$file" ]; then
            echo "✅ $file found"
        else
            echo "❌ $file not found"
        fi
    done
    
    echo ""
    echo "💡 To test locally:"
    echo "1. Activate virtual environment: source venv/bin/activate"
    echo "2. Install requirements: pip install -r requirements.txt"
    echo "3. Set environment: export OPENAI_API_KEY=your_key_here"
    echo "4. Run app: python app.py"
}

# Function to create WordPress plugin zip
create_wordpress_package() {
    echo ""
    echo "📦 Creating WordPress Plugin Package..."
    
    if [ -d "wordpress_widget" ]; then
        # Create zip file
        zip_name="palms-chatbot-wordpress-plugin.zip"
        cd wordpress_widget
        zip -r "../$zip_name" . -x "*.DS_Store" "*.git*"
        cd ..
        
        echo "✅ WordPress plugin package created: $zip_name"
        echo ""
        echo "📋 Installation steps:"
        echo "1. Go to WordPress Admin → Plugins → Add New → Upload Plugin"
        echo "2. Upload $zip_name"
        echo "3. Activate the plugin"
        echo "4. Go to Settings → PALMS™ Chatbot"
        echo "5. Enter your API URL and save settings"
    else
        echo "❌ WordPress widget folder not found"
    fi
}

# Main menu
echo ""
echo "What would you like to do?"
echo ""
echo "1) Deploy to Heroku (Recommended)"
echo "2) Show Railway deployment instructions"
echo "3) Show DigitalOcean deployment instructions"
echo "4) Test local setup"
echo "5) Create WordPress plugin package"
echo "6) Show all deployment URLs"
echo "7) Exit"
echo ""

read -p "Choose an option (1-7): " choice

case $choice in
    1)
        deploy_to_heroku
        ;;
    2)
        deploy_to_railway
        ;;
    3)
        deploy_to_digitalocean
        ;;
    4)
        test_local
        ;;
    5)
        create_wordpress_package
        ;;
    6)
        echo ""
        echo "🌐 Popular Deployment Platforms:"
        echo "==============================="
        echo ""
        echo "🟢 Heroku (Easiest)"
        echo "   - Free tier available"
        echo "   - Easy deployment"
        echo "   - URL: https://your-app-name.herokuapp.com"
        echo ""
        echo "🚄 Railway"
        echo "   - Modern platform"
        echo "   - GitHub integration"
        echo "   - URL: https://your-app-name.up.railway.app"
        echo ""
        echo "🌊 DigitalOcean App Platform"
        echo "   - $5/month"
        echo "   - Reliable performance"
        echo "   - URL: https://your-app-name-xxxxx.ondigitalocean.app"
        echo ""
        echo "☁️  Others: Vercel, Netlify Functions, AWS Lambda, Google Cloud Run"
        ;;
    7)
        echo "👋 Happy deploying!"
        exit 0
        ;;
    *)
        echo "❌ Invalid option. Please choose 1-7."
        ;;
esac

echo ""
echo "🎉 Deployment helper completed!"
echo "📚 For detailed instructions, see: wordpress_widget/deployment-guide.html"
