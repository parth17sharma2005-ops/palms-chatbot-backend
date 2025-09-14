# utils.py - Utility Functions and Helpers
import os
import hashlib
import time
import re
import csv
from datetime import datetime
import json
import logging
from functools import wraps
from flask import request, jsonify, current_app

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class SecurityUtils:
    """Security-related utilities"""
    
    @staticmethod
    def sanitize_input(text):
        """Basic input sanitization"""
        if not isinstance(text, str):
            return str(text)
        
        # Remove potentially dangerous characters
        dangerous_chars = ['<', '>', '"', "'", '&', '\x00', '\r']
        for char in dangerous_chars:
            text = text.replace(char, '')
        
        return text.strip()
    
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def is_business_email(email):
        """Check if email is from a business domain"""
        personal_domains = {
            'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 
            'aol.com', 'icloud.com', 'protonmail.com', 'zoho.com',
            'live.com', 'msn.com', 'ymail.com', 'rocketmail.com'
        }
        try:
            domain = email.lower().split('@')[1]
            return domain not in personal_domains
        except (IndexError, AttributeError):
            return False

class FileUtils:
    """File handling utilities"""
    
    @staticmethod
    def allowed_file(filename, allowed_extensions=None):
        """Check if file extension is allowed"""
        if allowed_extensions is None:
            allowed_extensions = current_app.config['ALLOWED_EXTENSIONS']
        
        return ('.' in filename and 
                filename.rsplit('.', 1)[1].lower() in allowed_extensions)
    
    @staticmethod
    def secure_filename(filename):
        """Create a secure filename"""
        from werkzeug.utils import secure_filename
        return secure_filename(filename)
    
    @staticmethod
    def get_file_hash(filepath):
        """Get MD5 hash of a file"""
        hash_md5 = hashlib.md5()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()

class LeadManager:
    """Handle lead management operations"""
    
    def __init__(self, leads_file='leads.csv'):
        self.leads_file = leads_file
        self._ensure_leads_file_exists()
    
    def _ensure_leads_file_exists(self):
        """Ensure leads file exists with proper headers"""
        if not os.path.exists(self.leads_file):
            with open(self.leads_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Timestamp', 'Name', 'Email', 'Company', 'Source', 'Notes'])
    
    def save_lead(self, name, email, company='', source='chatbot', notes=''):
        """Save a new lead to the CSV file"""
        try:
            with open(self.leads_file, 'a', newline='') as f:
                writer = csv.writer(f)
                timestamp = datetime.now().isoformat()
                writer.writerow([timestamp, name, email, company, source, notes])
            
            logger.info(f"Lead saved: {email}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to save lead: {e}")
            return False
    
    def get_all_leads(self):
        """Get all leads from the CSV file"""
        try:
            leads = []
            with open(self.leads_file, 'r', newline='') as f:
                reader = csv.DictReader(f)
                leads = list(reader)
            return leads
        except Exception as e:
            logger.error(f"Failed to read leads: {e}")
            return []
    
    def get_leads_count(self):
        """Get total number of leads"""
        return len(self.get_all_leads())

class ChatAnalytics:
    """Analytics for chat interactions"""
    
    def __init__(self, analytics_file='analytics.json'):
        self.analytics_file = analytics_file
        self._ensure_analytics_file_exists()
    
    def _ensure_analytics_file_exists(self):
        """Ensure analytics file exists"""
        if not os.path.exists(self.analytics_file):
            initial_data = {
                'total_chats': 0,
                'demo_requests': 0,
                'leads_captured': 0,
                'common_questions': {},
                'daily_stats': {}
            }
            with open(self.analytics_file, 'w') as f:
                json.dump(initial_data, f, indent=2)
    
    def log_chat(self, user_message, bot_response, demo_requested=False, lead_captured=False):
        """Log a chat interaction"""
        try:
            # Load current data
            with open(self.analytics_file, 'r') as f:
                data = json.load(f)
            
            # Update counters
            data['total_chats'] += 1
            if demo_requested:
                data['demo_requests'] += 1
            if lead_captured:
                data['leads_captured'] += 1
            
            # Track common questions (simplified)
            question_key = user_message.lower()[:50]  # First 50 chars
            data['common_questions'][question_key] = data['common_questions'].get(question_key, 0) + 1
            
            # Daily stats
            today = datetime.now().strftime('%Y-%m-%d')
            if today not in data['daily_stats']:
                data['daily_stats'][today] = {'chats': 0, 'demos': 0, 'leads': 0}
            
            data['daily_stats'][today]['chats'] += 1
            if demo_requested:
                data['daily_stats'][today]['demos'] += 1
            if lead_captured:
                data['daily_stats'][today]['leads'] += 1
            
            # Save updated data
            with open(self.analytics_file, 'w') as f:
                json.dump(data, f, indent=2)
                
        except Exception as e:
            logger.error(f"Failed to log analytics: {e}")
    
    def get_analytics(self):
        """Get current analytics data"""
        try:
            with open(self.analytics_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to read analytics: {e}")
            return {}

def rate_limit_key():
    """Generate rate limit key based on IP and user agent"""
    return f"{request.remote_addr}:{hashlib.md5(request.headers.get('User-Agent', '').encode()).hexdigest()[:8]}"

def require_api_key(f):
    """Decorator to require API key for certain endpoints"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        expected_key = current_app.config.get('API_KEY')
        
        if expected_key and api_key != expected_key:
            return jsonify({'error': 'Invalid or missing API key'}), 401
        
        return f(*args, **kwargs)
    return decorated_function

def validate_json_input(required_fields):
    """Decorator to validate JSON input"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not request.is_json:
                return jsonify({'error': 'Content-Type must be application/json'}), 400
            
            data = request.get_json()
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                return jsonify({
                    'error': f'Missing required fields: {", ".join(missing_fields)}'
                }), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# Error handlers
def handle_validation_error(error):
    """Handle validation errors"""
    logger.warning(f"Validation error: {error}")
    return jsonify({'error': 'Invalid input data'}), 400

def handle_server_error(error):
    """Handle server errors"""
    logger.error(f"Server error: {error}")
    return jsonify({'error': 'Internal server error'}), 500

# Initialize utilities
lead_manager = LeadManager()
chat_analytics = ChatAnalytics()
security_utils = SecurityUtils()
file_utils = FileUtils()
