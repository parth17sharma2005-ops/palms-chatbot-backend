# PALMS™ Chatbot WordPress Widget

## 🚀 Quick Start Guide

This package contains everything you need to deploy the PALMS™ chatbot widget to your WordPress site and replace any existing chatbot.

## 📁 Files Overview

```
wordpress_widget/
├── assets/
│   ├── palms-chatbot.css       # Widget styling
│   └── palms-chatbot.js        # Widget functionality
├── palms-chatbot-plugin.php    # Complete WordPress plugin (RECOMMENDED)
├── deployment-guide.html       # Detailed deployment guide
└── README.md                   # This file
```

## 🎯 Deployment Options

### Option 1: WordPress Plugin (EASIEST) ⭐

1. **Upload the Plugin**
   - Zip the entire `wordpress_widget` folder
   - Go to WordPress Admin → Plugins → Add New → Upload Plugin
   - Upload and activate the plugin

2. **Configure Settings**
   - Go to Settings → PALMS™ Chatbot
   - Enter your backend API URL (e.g., `https://your-app.herokuapp.com`)
   - Save settings

3. **Done!** The plugin will automatically:
   - Remove existing chatbots
   - Install PALMS™ chatbot widget
   - Handle all styling and functionality

### Option 2: Manual Integration

1. **Upload Files**
   - Upload `assets/palms-chatbot.css` to your theme's CSS folder
   - Upload `assets/palms-chatbot.js` to your theme's JS folder

2. **Add to functions.php**
   ```php
   function enqueue_palms_chatbot() {
       if (!is_admin()) {
           wp_enqueue_style('palms-chatbot-css', get_template_directory_uri() . '/path/to/palms-chatbot.css');
           wp_enqueue_script('palms-chatbot-js', get_template_directory_uri() . '/path/to/palms-chatbot.js');
           wp_localize_script('palms-chatbot-js', 'palmsChatbotConfig', array(
               'apiUrl' => 'https://your-backend-url.herokuapp.com'
           ));
       }
   }
   add_action('wp_enqueue_scripts', 'enqueue_palms_chatbot');
   ```

## 🔧 Backend Deployment

### Prerequisites
- Deploy your Flask app to a hosting service (Heroku, DigitalOcean, Railway, etc.)
- Set up CORS to allow your WordPress domain
- Configure environment variables (OpenAI API key)

### Quick Heroku Deployment
```bash
# In your Flask app directory
heroku create your-palms-chatbot-api
heroku config:set OPENAI_API_KEY=your_api_key_here
git push heroku main
```

### Add CORS Support
Add to your `app.py`:
```python
from flask_cors import CORS
CORS(app, origins=["https://your-wordpress-site.com"])
```

## 🧪 Testing Checklist

- [ ] Backend API is deployed and accessible
- [ ] CORS is configured correctly
- [ ] WordPress site loads without errors
- [ ] Old chatbot is removed/hidden
- [ ] PALMS™ chatbot appears in bottom-right
- [ ] Chat functionality works
- [ ] Demo form submissions work
- [ ] Mobile responsive design works

## 🎨 Customization

### Colors
Edit `palms-chatbot.css` to change colors:
- `#2F5D50` - Forest Tech Green (bot bubbles, header)
- `#F2F4F6` - Light Neutral Gray (user bubbles, backgrounds)
- `#3A80BA` - Tech Blue (buttons, accents)

### Behavior
Edit `palms-chatbot.js` configuration:
- `autoOpen`: Set to `false` to disable auto-opening
- `autoOpenDelay`: Change delay in milliseconds
- `logoUrl`: Update logo image URL

## 🔍 Troubleshooting

### Chatbot doesn't appear
1. Check browser console for errors (F12 → Console)
2. Verify file paths are correct
3. Clear WordPress cache
4. Check if files uploaded successfully

### Chat doesn't work
1. Verify API URL is correct and accessible
2. Check CORS configuration
3. Ensure Flask app is running
4. Verify OpenAI API key is set

### Old chatbot still shows
1. Clear all caches (WordPress, CDN, browser)
2. Deactivate other chatbot plugins
3. Check theme files for chatbot embed codes
4. Look for iframe embeds in widgets/customizer

## 📞 Support

If you encounter issues:

1. **Gather Information:**
   - WordPress version and theme
   - Browser console errors
   - Server error logs
   - Plugin conflict tests

2. **Common Solutions:**
   - Clear all caches
   - Test in incognito mode
   - Deactivate other plugins temporarily
   - Check file permissions

3. **Manual Cleanup:**
   If automatic chatbot removal doesn't work, manually remove:
   - Chatbot plugins
   - Embed codes in theme files
   - Widget area chatbots
   - Custom CSS/JS in customizer

## 🚀 Go Live

Once everything works:

1. **Monitor Performance**
   - Check API response times
   - Monitor error logs
   - Test on different devices

2. **Track Results**
   - Monitor leads.csv for submissions
   - Set up analytics if needed
   - A/B test different configurations

3. **Maintain**
   - Keep backend server running
   - Monitor OpenAI API usage
   - Update configurations as needed

---

**Ready to deploy?** Start with Option 1 (WordPress Plugin) for the easiest setup!
