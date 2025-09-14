<?php
/**
 * Plugin Name: PALMS™ Chatbot Widget
 * Plugin URI: https://www.onpalms.com
 * Description: Intelligent warehouse management chatbot widget for PALMS™. Replaces existing chatbots and provides seamless customer interaction.
 * Version: 1.0.0
 * Author: PALMS™ Team
 * License: GPL v2 or later
 */

// Prevent direct access
if (!defined('ABSPATH')) {
    exit;
}

class PalmsChatbotPlugin {
    
    private $api_url;
    private $logo_url;
    
    public function __construct() {
        $this->api_url = get_option('palms_chatbot_api_url', 'https://your-backend-domain.com');
        $this->logo_url = get_option('palms_chatbot_logo_url', 'https://www.onpalms.com/wp-content/uploads/2023/01/onpalms_logo.png');
        
        add_action('init', array($this, 'init'));
        add_action('wp_enqueue_scripts', array($this, 'enqueue_scripts'));
        add_action('wp_footer', array($this, 'render_chatbot'));
        add_action('admin_menu', array($this, 'add_admin_menu'));
        add_action('admin_init', array($this, 'admin_init'));
        
        // Add settings link to plugins page
        add_filter('plugin_action_links_' . plugin_basename(__FILE__), array($this, 'add_settings_link'));
        
        // Hook to remove other chatbots
        add_action('wp_head', array($this, 'remove_other_chatbots'), 1);
    }
    
    public function init() {
        // Plugin initialization
    }
    
    public function enqueue_scripts() {
        if (!is_admin()) {
            // Enqueue CSS
            wp_enqueue_style(
                'palms-chatbot-css',
                plugins_url('assets/palms-chatbot.css', __FILE__),
                array(),
                '1.0.0'
            );
            
            // Enqueue JavaScript
            wp_enqueue_script(
                'palms-chatbot-js',
                plugins_url('assets/palms-chatbot.js', __FILE__),
                array(),
                '1.0.0',
                true
            );
            
            // Pass configuration to JavaScript
            wp_localize_script('palms-chatbot-js', 'palmsChatbotConfig', array(
                'apiUrl' => $this->api_url,
                'logoUrl' => $this->logo_url,
                'autoOpen' => get_option('palms_chatbot_auto_open', true),
                'autoOpenDelay' => get_option('palms_chatbot_auto_open_delay', 3000)
            ));
        }
    }
    
    public function render_chatbot() {
        if (!is_admin()) {
            echo '<script>
document.addEventListener("DOMContentLoaded", function() {
    // Remove existing chatbots
    PalmsChatbotWidget.removeExistingChatbots();
    
    // Initialize PALMS chatbot with WordPress config
    if (typeof palmsChatbotConfig !== "undefined") {
        window.palmsChatbot = new PalmsChatbotWidget(palmsChatbotConfig);
    }
});
</script>';
        }
    }
    
    public function remove_other_chatbots() {
        // Add CSS to hide common chatbot elements
        echo '<style>
/* Hide common chatbot widgets */
#intercom-container,
.intercom-app,
#zendesk-widget-container,
.zopim,
#drift-widget,
#freshchat-widget,
[id*="livechat"],
[class*="livechat"],
[id*="tawk"],
[class*="tawk"],
[id*="crisp"],
[class*="crisp"] {
    display: none !important;
}
</style>';
        
        // JavaScript to remove chatbot scripts
        echo '<script>
document.addEventListener("DOMContentLoaded", function() {
    // Remove common chatbot scripts
    var scripts = document.querySelectorAll(\'script[src*="intercom"], script[src*="zendesk"], script[src*="drift"], script[src*="freshchat"], script[src*="tawk"], script[src*="crisp"]\');
    scripts.forEach(function(script) {
        if (script.parentNode) {
            script.parentNode.removeChild(script);
        }
    });
});
</script>';
    }
    
    public function add_admin_menu() {
        add_options_page(
            'PALMS™ Chatbot Settings',
            'PALMS™ Chatbot',
            'manage_options',
            'palms-chatbot-settings',
            array($this, 'admin_page')
        );
    }
    
    public function admin_init() {
        register_setting('palms_chatbot_settings', 'palms_chatbot_api_url');
        register_setting('palms_chatbot_settings', 'palms_chatbot_logo_url');
        register_setting('palms_chatbot_settings', 'palms_chatbot_auto_open');
        register_setting('palms_chatbot_settings', 'palms_chatbot_auto_open_delay');
        
        add_settings_section(
            'palms_chatbot_main_section',
            'Main Settings',
            array($this, 'main_section_callback'),
            'palms-chatbot-settings'
        );
        
        add_settings_field(
            'palms_chatbot_api_url',
            'API URL',
            array($this, 'api_url_callback'),
            'palms-chatbot-settings',
            'palms_chatbot_main_section'
        );
        
        add_settings_field(
            'palms_chatbot_logo_url',
            'Logo URL',
            array($this, 'logo_url_callback'),
            'palms-chatbot-settings',
            'palms_chatbot_main_section'
        );
        
        add_settings_field(
            'palms_chatbot_auto_open',
            'Auto Open Chatbot',
            array($this, 'auto_open_callback'),
            'palms-chatbot-settings',
            'palms_chatbot_main_section'
        );
        
        add_settings_field(
            'palms_chatbot_auto_open_delay',
            'Auto Open Delay (ms)',
            array($this, 'auto_open_delay_callback'),
            'palms-chatbot-settings',
            'palms_chatbot_main_section'
        );
    }
    
    public function main_section_callback() {
        echo '<p>Configure your PALMS™ Chatbot widget settings below:</p>';
    }
    
    public function api_url_callback() {
        $value = get_option('palms_chatbot_api_url', 'https://your-backend-domain.com');
        echo '<input type="url" name="palms_chatbot_api_url" value="' . esc_attr($value) . '" style="width: 400px;" />';
        echo '<p class="description">Enter the URL of your PALMS™ chatbot backend API (e.g., https://your-app.herokuapp.com)</p>';
    }
    
    public function logo_url_callback() {
        $value = get_option('palms_chatbot_logo_url', 'https://www.onpalms.com/wp-content/uploads/2023/01/onpalms_logo.png');
        echo '<input type="url" name="palms_chatbot_logo_url" value="' . esc_attr($value) . '" style="width: 400px;" />';
        echo '<p class="description">URL to the PALMS™ logo image</p>';
    }
    
    public function auto_open_callback() {
        $value = get_option('palms_chatbot_auto_open', true);
        echo '<input type="checkbox" name="palms_chatbot_auto_open" value="1" ' . checked(1, $value, false) . ' />';
        echo '<label for="palms_chatbot_auto_open"> Automatically open chatbot after page load</label>';
    }
    
    public function auto_open_delay_callback() {
        $value = get_option('palms_chatbot_auto_open_delay', 3000);
        echo '<input type="number" name="palms_chatbot_auto_open_delay" value="' . esc_attr($value) . '" min="1000" max="10000" step="500" />';
        echo '<p class="description">Delay in milliseconds before auto-opening (1000-10000)</p>';
    }
    
    public function admin_page() {
        ?>
        <div class="wrap">
            <h1>PALMS™ Chatbot Settings</h1>
            
            <div class="notice notice-info">
                <p><strong>Welcome to PALMS™ Chatbot Widget!</strong></p>
                <p>This plugin will automatically replace any existing chatbot widgets on your site and install the PALMS™ intelligent warehouse management chatbot.</p>
            </div>
            
            <form method="post" action="options.php">
                <?php
                settings_fields('palms_chatbot_settings');
                do_settings_sections('palms-chatbot-settings');
                submit_button();
                ?>
            </form>
            
            <div class="card" style="max-width: 600px; margin-top: 20px;">
                <h2>Setup Instructions</h2>
                <ol>
                    <li><strong>Deploy Your Backend:</strong> Make sure your PALMS™ Flask application is deployed and running (Heroku, DigitalOcean, etc.)</li>
                    <li><strong>Update API URL:</strong> Enter your backend API URL in the field above</li>
                    <li><strong>Save Settings:</strong> Click "Save Changes" to apply your configuration</li>
                    <li><strong>Test:</strong> Visit your website to see the chatbot in action</li>
                </ol>
            </div>
            
            <div class="card" style="max-width: 600px; margin-top: 20px;">
                <h2>Features</h2>
                <ul>
                    <li>✅ Automatically removes existing chatbot widgets</li>
                    <li>✅ Intelligent responses about PALMS™ warehouse management</li>
                    <li>✅ Lead capture and demo scheduling</li>
                    <li>✅ Mobile-responsive design</li>
                    <li>✅ Customizable auto-open behavior</li>
                </ul>
            </div>
            
            <div class="card" style="max-width: 600px; margin-top: 20px;">
                <h2>Support</h2>
                <p>If you need assistance with setup or configuration, please contact the PALMS™ team.</p>
                <p><strong>Need to remove old chatbots manually?</strong> The plugin automatically attempts to hide common chatbot widgets, but you may need to:</p>
                <ul>
                    <li>Deactivate other chatbot plugins</li>
                    <li>Remove chatbot embed codes from your theme</li>
                    <li>Clear any caching plugins</li>
                </ul>
            </div>
        </div>
        <?php
    }
    
    public function add_settings_link($links) {
        $settings_link = '<a href="options-general.php?page=palms-chatbot-settings">Settings</a>';
        array_unshift($links, $settings_link);
        return $links;
    }
}

// Initialize the plugin
new PalmsChatbotPlugin();

// Activation hook
register_activation_hook(__FILE__, function() {
    // Set default options
    add_option('palms_chatbot_api_url', 'https://your-backend-domain.com');
    add_option('palms_chatbot_logo_url', 'https://www.onpalms.com/wp-content/uploads/2023/01/onpalms_logo.png');
    add_option('palms_chatbot_auto_open', true);
    add_option('palms_chatbot_auto_open_delay', 3000);
});

// Deactivation hook
register_deactivation_hook(__FILE__, function() {
    // Clean up if needed
});
?>
