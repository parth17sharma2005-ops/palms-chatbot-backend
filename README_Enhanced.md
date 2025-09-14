# 🤖 PALMS™ Chatbot Backend - Production Ready

A robust, scalable backend for the PALMS™ Warehouse Management System chatbot with advanced features, analytics, and production deployment support.

## ✨ Features

### 🚀 **Core Functionality**
- **Smart Chat Engine**: AI-powered responses with contextual understanding
- **Lead Capture**: Automatic business lead detection and storage
- **File Processing**: PDF upload and analysis support
- **Demo Requests**: Intelligent demo request detection and handling

### 🛡️ **Security & Performance**
- **Rate Limiting**: Prevents abuse with configurable limits
- **Input Sanitization**: XSS protection and input validation
- **Business Email Validation**: Filters personal emails from leads
- **API Key Protection**: Secure admin endpoints
- **CORS Configuration**: Proper cross-origin resource sharing

### 📊 **Analytics & Monitoring**
- **Real-time Analytics**: Chat interactions, demo requests, conversion rates
- **Health Monitoring**: System status and performance metrics
- **Lead Management**: CSV export and dashboard view
- **Error Logging**: Comprehensive error tracking and debugging

### 🔧 **DevOps Ready**
- **Environment Configuration**: Flexible config management
- **Docker Support**: Containerization ready
- **Auto-scaling**: Gunicorn with multiple workers
- **Backup System**: Automated data backups
- **Testing Suite**: Comprehensive test coverage

## 📋 Quick Start

### 1. **Setup Environment**
```bash
# Clone and setup
git clone <your-repo>
cd salesbot_2

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. **Configure Environment**
```bash
# Copy environment template
cp .env.example .env

# Edit with your settings
nano .env
```

**Required Environment Variables:**
```bash
OPENAI_API_KEY=your_openai_api_key_here
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
```

### 3. **Run Development Server**
```bash
# Easy startup
python start_server.py

# Or manually
python app_enhanced.py
```

### 4. **Test the API**
```bash
# Health check
curl http://localhost:8000/health

# Chat test
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, tell me about PALMS"}'
```

## 🚀 Production Deployment

### **Option 1: Render (Recommended)**
1. Push code to GitHub
2. Connect to Render.com
3. Set environment variables in Render dashboard
4. Deploy automatically

### **Option 2: Heroku**
```bash
# Install Heroku CLI
brew install heroku/brew/heroku  # macOS
# or download from https://devcenter.heroku.com/articles/heroku-cli

# Deploy
heroku create your-app-name
heroku config:set OPENAI_API_KEY=your_key_here
git push heroku main
```

### **Option 3: DigitalOcean App Platform**
1. Create account at DigitalOcean
2. Use App Platform
3. Connect GitHub repository
4. Set build/run commands:
   - **Build**: `pip install -r requirements.txt`
   - **Run**: `gunicorn app_enhanced:app --bind 0.0.0.0:$PORT`

### **Option 4: VPS/Self-Hosted**
```bash
# Run deployment script
./deploy.sh

# Manual production setup
gunicorn app_enhanced:app --bind 0.0.0.0:8000 --workers 4
```

## 🔧 API Documentation

### **Public Endpoints**

#### `GET /health`
System health check
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "version": "2.0",
  "openai_api": "configured",
  "total_leads": 42
}
```

#### `POST /chat`
Chat with the AI assistant
```json
// Request
{
  "message": "Tell me about PALMS WMS"
}

// Response
{
  "response": "PALMS™ is a comprehensive warehouse management system...",
  "show_demo_popup": false,
  "show_options": true,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### `POST /save_lead`
Capture a business lead
```json
// Request
{
  "name": "John Doe",
  "email": "john@company.com",
  "company": "Acme Corp"
}

// Response
{
  "success": true,
  "message": "Thank you! Our sales team will contact you soon."
}
```

### **Protected Endpoints (Require API Key)**

Set `X-API-Key` header with your API key.

#### `GET /leads`
View leads dashboard (HTML)

#### `GET /leads/download`
Download leads as CSV

#### `GET /analytics`
Get analytics data (JSON)

## 📊 Analytics Dashboard

Access at `/leads` (requires API key) to view:
- 📈 Total leads and conversion rates
- 💬 Chat interaction statistics  
- 📅 Daily activity trends
- 📥 Lead download and management

## 🛠️ Development

### **File Structure**
```
salesbot_2/
├── app_enhanced.py     # Main Flask application
├── config.py          # Configuration management
├── utils.py           # Utility functions and classes
├── chat.py            # AI chat logic
├── retriever.py       # Document retrieval
├── test_app.py        # Test suite
├── start_server.py    # Development startup
├── deploy.sh          # Deployment script
├── requirements.txt   # Dependencies
├── .env.example       # Environment template
└── Procfile          # Production server config
```

### **Running Tests**
```bash
# Run all tests
python -m pytest test_app.py -v

# Run specific test
python -m pytest test_app.py::TestSecurityUtils -v

# Test coverage
pip install pytest-cov
python -m pytest --cov=. test_app.py
```

### **Adding New Features**
1. Add logic to appropriate module (`utils.py`, `chat.py`)
2. Create endpoint in `app_enhanced.py`
3. Add tests in `test_app.py`
4. Update documentation

## 🔒 Security Considerations

- ✅ Input sanitization prevents XSS attacks
- ✅ Rate limiting prevents abuse
- ✅ Business email validation filters leads
- ✅ API key protection for admin functions
- ✅ CORS properly configured
- ✅ Environment variables for secrets

## 🔍 Monitoring & Logging

### **Logs Location**
- Development: Console output
- Production: `logs/app.log`

### **Health Monitoring**
Monitor `/health` endpoint for:
- Application status
- OpenAI API connectivity
- File system access
- Lead count metrics

## 🆘 Troubleshooting

### **Common Issues**

**"Module not found" errors**
```bash
pip install -r requirements.txt
source .venv/bin/activate
```

**"OpenAI API key not found"**
```bash
# Check .env file exists and contains:
OPENAI_API_KEY=your_actual_key_here
```

**Rate limit errors**
- Reduce request frequency
- Check rate limiting configuration in `config.py`

**CORS errors**
- Add your domain to `CORS_ORIGINS` in `.env`
- Check frontend is making requests to correct backend URL

### **Debug Mode**
```bash
export FLASK_ENV=development
python app_enhanced.py
```

## 📞 Support

For technical support:
1. Check logs in `logs/app.log`
2. Test with `/health` endpoint
3. Verify environment variables
4. Run test suite: `python -m pytest test_app.py -v`

## 📈 Performance Tuning

### **Production Settings**
```bash
# Gunicorn configuration
gunicorn app_enhanced:app \
  --bind 0.0.0.0:8000 \
  --workers 4 \
  --timeout 120 \
  --max-requests 1000 \
  --max-requests-jitter 50
```

### **Scaling Considerations**
- Use Redis for rate limiting storage
- Add database for lead storage
- Implement caching for AI responses
- Use CDN for static assets

---

**Built with ❤️ for PALMS™ Warehouse Management System**

*Version 2.0 - Production Ready*
