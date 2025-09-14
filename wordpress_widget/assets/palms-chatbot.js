/**
 * PALMS™ Chatbot Widget for WordPress
 * Version: 1.0.0
 * Description: Standalone chatbot widget that can be embedded in any WordPress site
 */

class PalmsChatbotWidget {
    constructor(config = {}) {
        this.config = {
            apiUrl: config.apiUrl || 'https://your-backend-domain.com',
            logoUrl: config.logoUrl || 'https://www.onpalms.com/wp-content/uploads/2023/01/onpalms_logo.png',
            autoOpen: config.autoOpen !== false,
            autoOpenDelay: config.autoOpenDelay || 3000,
            ...config
        };
        
        this.minimized = true;
        this.optionsShownOnce = false;
        this.widget = null;
        this.body = null;
        this.inputArea = null;
        this.demoPopup = null;
        
        this.init();
    }

    init() {
        this.createWidget();
        this.attachEventListeners();
        
        if (this.config.autoOpen) {
            setTimeout(() => {
                this.openChat();
                if (this.body.children.length === 0) {
                    setTimeout(() => {
                        this.addMessage("Hello. I am PALMS assistant and here to help you.", false);
                    }, 1000);
                }
            }, this.config.autoOpenDelay);
        }
    }

    createWidget() {
        // Create main widget container
        this.widget = document.createElement('div');
        this.widget.id = 'palms-chatbot-widget';
        this.widget.className = 'minimized';
        
        // Create header
        const header = document.createElement('div');
        header.id = 'palms-chatbot-header';
        header.innerHTML = `
            <span id="palms-chatbot-title">PALMS Assistant</span>
            <button id="palms-chatbot-minimize-btn" title="Minimize">
                <svg viewBox="0 0 20 20" fill="currentColor">
                    <rect x="4" y="9" width="12" height="2" rx="1" fill="currentColor"/>
                </svg>
            </button>
            <img id="palms-chat-icon-img" src="${this.config.logoUrl}" alt="PALMS Logo" style="width:40px;height:40px;display:none;cursor:pointer;border-radius:50%;box-shadow:0 2px 8px rgba(0,0,0,0.12);background:#fff;" />
        `;
        
        // Create body
        this.body = document.createElement('div');
        this.body.id = 'palms-chatbot-body';
        this.body.style.display = 'none';
        
        // Create input area
        this.inputArea = document.createElement('form');
        this.inputArea.id = 'palms-chatbot-input-area';
        this.inputArea.style.display = 'none';
        this.inputArea.innerHTML = `
            <input type="text" id="palms-chatbot-input" placeholder="Ask about PALMS™..." autocomplete="off" />
            <button type="submit" id="palms-chatbot-send" style="font-size:1.5rem; width:48px; height:48px; display:flex; align-items:center; justify-content:center; background:#3A80BA; color:#fff; border:none; border-radius:8px; margin-left:8px; cursor:pointer;">➤</button>
            <div id="palms-demo-popup">
                <label for="palms-demo-name">Name</label>
                <input type="text" id="palms-demo-name" placeholder="Name" />
                <label for="palms-demo-email">Email</label>
                <input type="email" id="palms-demo-email" placeholder="Business Email" />
                <button id="palms-demo-submit" type="button">Request Demo</button>
            </div>
            <div id="palms-chatbot-disclaimer">Disclaimer: This chatbot provides information for general purposes only and does not constitute professional advice.</div>
        `;
        
        // Assemble widget
        this.widget.appendChild(header);
        this.widget.appendChild(this.body);
        this.widget.appendChild(this.inputArea);
        
        // Add to page
        document.body.appendChild(this.widget);
        
        // Store references
        this.demoPopup = document.getElementById('palms-demo-popup');
    }

    attachEventListeners() {
        const minimizeBtn = document.getElementById('palms-chatbot-minimize-btn');
        const chatIcon = document.getElementById('palms-chat-icon-img');
        const demoSubmit = document.getElementById('palms-demo-submit');
        
        // Minimize button
        minimizeBtn.addEventListener('click', (e) => {
            this.minimizeChat();
            e.stopPropagation();
        });
        
        // Chat icon (open when minimized)
        chatIcon.addEventListener('click', (e) => {
            this.openChat();
            e.stopPropagation();
            if (this.body.children.length === 0) {
                setTimeout(() => {
                    this.addMessage("Hello. I am PALMS assistant and here to help you.", false);
                }, 1000);
            }
        });
        
        // Input form submission
        this.inputArea.addEventListener('submit', (e) => {
            e.preventDefault();
            this.handleUserMessage();
        });
        
        // Demo form submission
        demoSubmit.addEventListener('click', (e) => {
            e.preventDefault();
            this.handleDemoSubmission();
        });
        
        // Hide demo popup when clicking outside
        document.addEventListener('mousedown', (e) => {
            if (this.demoPopup.style.display === 'flex' && !this.demoPopup.contains(e.target)) {
                this.hideDemoPopup();
            }
        });
    }

    openChat() {
        this.minimized = false;
        this.setMinimizedState(false);
    }

    minimizeChat() {
        this.minimized = true;
        this.setMinimizedState(true);
    }

    setMinimizedState(minimized) {
        this.widget.classList.add('animating');
        setTimeout(() => this.widget.classList.remove('animating'), 350);

        const chatIcon = document.getElementById('palms-chat-icon-img');
        
        if (minimized) {
            this.widget.classList.add('minimized');
            this.body.style.display = 'none';
            this.inputArea.style.display = 'none';
            chatIcon.style.display = 'inline';
            this.hideDemoPopup();
        } else {
            this.widget.classList.remove('minimized');
            this.body.style.display = '';
            this.inputArea.style.display = '';
            chatIcon.style.display = 'none';
        }
    }

    markdownToHtml(text) {
        return text.replace(/\*\*(.*?)\*\*/g, '<b>$1</b>');
    }

    addMessage(text, isUser = false, isDemoForm = false, showOptions = false, lastUserQuestion = "") {
        if (isDemoForm) {
            const msg = document.createElement('div');
            msg.className = 'palms-chat-message bot';
            msg.innerHTML = `
                <form id="palms-demo-form-bubble" style="display:flex;flex-direction:column;gap:8px;">
                    <input type="text" id="palms-demo-name-bubble" placeholder="Name" style="padding:8px;border-radius:8px;border:1px solid #ccc;background:#fffcd8;" />
                    <input type="email" id="palms-demo-email-bubble" placeholder="Business Email" style="padding:8px;border-radius:8px;border:1px solid #ccc;background:#fffcd8;" />
                    <button type="submit" style="background:#60a5fa;color:#fff;border:none;border-radius:8px;padding:10px 0;font-size:1rem;cursor:pointer;">Request Demo</button>
                </form>
            `;
            this.body.appendChild(msg);
            this.body.scrollTop = this.body.scrollHeight;
            
            // Handle form submission
            msg.querySelector('#palms-demo-form-bubble').addEventListener('submit', async (e) => {
                e.preventDefault();
                const name = msg.querySelector('#palms-demo-name-bubble').value.trim();
                const email = msg.querySelector('#palms-demo-email-bubble').value.trim();
                
                if (!name || !email) {
                    this.addMessage("Please enter both name and email.", false);
                    return;
                }
                
                msg.remove();
                
                try {
                    const response = await fetch(`${this.config.apiUrl}/save_lead`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ name, email })
                    });
                    const result = await response.json();
                    
                    if (!result.success) {
                        this.addMessage(result.message, false);
                        if (result.message === "Please provide a business email address.") {
                            setTimeout(() => {
                                this.addMessage('', false, true);
                            }, 1000);
                        }
                    } else {
                        this.addMessage(result.message, false);
                    }
                } catch (err) {
                    this.addMessage("Error submitting demo request.", false);
                }
            });
            return;
        }

        const msg = document.createElement('div');
        msg.className = 'palms-chat-message' + (isUser ? ' user' : ' bot');
        msg.innerHTML = isUser ? text : this.markdownToHtml(text);
        this.body.appendChild(msg);
        this.body.scrollTop = this.body.scrollHeight;

        // Show options after first relevant bot response
        if (showOptions && !this.optionsShownOnce) {
            this.optionsShownOnce = true;
            setTimeout(() => {
                this.addMessage('Does that answer your question? You can also ask another question by typing it in the chat.', false);
                this.showOptionsButtons(lastUserQuestion);
            }, 1500);
        }
    }

    showOptionsButtons(lastUserQuestion) {
        const optionsDiv = document.createElement('div');
        optionsDiv.style.cssText = `
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-top: 10px;
            width: 75%;
            align-self: flex-start;
        `;

        const buttonStyle = `
            background: #2F5D50;
            color: #fff;
            border: none;
            border-radius: 8px;
            padding: 10px 0;
            font-size: 1rem;
            cursor: pointer;
            box-shadow: 0 1px 4px rgba(0,0,0,0.07);
            margin-bottom: 0;
            font-weight: 600;
            letter-spacing: 0.5px;
            transition: background 0.2s;
        `;

        // Elaborate button
        const btnElaborate = document.createElement('button');
        btnElaborate.textContent = 'Elaborate';
        btnElaborate.style.cssText = buttonStyle;
        btnElaborate.onclick = async () => {
            optionsDiv.remove();
            this.addMessage('Elaborate', true);
            this.addMessage('Elaborating...', false);
            
            try {
                const response = await fetch(`${this.config.apiUrl}/chat`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: 'Elaborate on: ' + lastUserQuestion })
                });
                const data = await response.json();
                this.addMessage(data.response || 'Sorry, no elaboration available.', false);
            } catch (err) {
                this.addMessage('Sorry, I encountered an error while elaborating.', false);
            }
        };

        // Book Demo button
        const btnDemo = document.createElement('button');
        btnDemo.textContent = 'Book a Demo';
        btnDemo.style.cssText = buttonStyle;
        btnDemo.onclick = () => {
            optionsDiv.remove();
            this.addMessage('Book a Demo', true);
            setTimeout(() => {
                this.addMessage('', false, true);
            }, 400);
        };

        // Contact Us button
        const btnContact = document.createElement('button');
        btnContact.textContent = 'Contact Us';
        btnContact.style.cssText = buttonStyle;
        btnContact.onclick = () => {
            optionsDiv.remove();
            this.addMessage('Contact Us', true);
            window.open('https://www.onpalms.com/contact/', '_blank');
        };

        optionsDiv.appendChild(btnElaborate);
        optionsDiv.appendChild(btnDemo);
        optionsDiv.appendChild(btnContact);
        this.body.appendChild(optionsDiv);
        this.body.scrollTop = this.body.scrollHeight;
    }

    addTypingBubble() {
        const typingBubble = document.createElement('div');
        typingBubble.className = 'palms-chat-message typing';
        typingBubble.innerHTML = `
            <span class="palms-typing-dots">
                <span></span><span></span><span></span>
            </span>
        `;
        this.body.appendChild(typingBubble);
        this.body.scrollTop = this.body.scrollHeight;
        return typingBubble;
    }

    removeTypingBubble() {
        const typingBubble = this.body.querySelector('.palms-chat-message.typing');
        if (typingBubble) typingBubble.remove();
    }

    async handleUserMessage() {
        const input = document.getElementById('palms-chatbot-input');
        const message = input.value.trim();
        if (!message) return;

        this.addMessage(message, true);
        input.value = '';

        const typingBubble = this.addTypingBubble();

        try {
            const response = await fetch(`${this.config.apiUrl}/chat`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message })
            });

            let data;
            try {
                data = await response.json();
            } catch (jsonErr) {
                this.removeTypingBubble();
                this.addMessage("Sorry, I'm experiencing a technical difficulty. Please try again or contact us directly at https://www.onpalms.com/contact/", false);
                return;
            }

            this.removeTypingBubble();
            
            let botText = "";
            if (data && typeof data === 'object' && typeof data.response === 'string' && data.response.trim().length > 0) {
                botText = data.response;
            } else {
                console.error('Unexpected backend response:', data);
                botText = "Sorry, I couldn't find an answer to that. Please try rephrasing your question or ask something else.";
            }

            this.addMessage(botText, false, false, data && data.show_options === true, message);

            if (data && data.show_demo_popup === true) {
                setTimeout(() => {
                    this.addMessage('', false, true);
                }, 1000);
            }
        } catch (err) {
            this.removeTypingBubble();
            this.addMessage("Sorry, I'm experiencing a technical difficulty. Please try again or contact us directly at https://www.onpalms.com/contact/", false);
        }
    }

    showDemoPopup() {
        this.demoPopup.style.display = 'flex';
    }

    hideDemoPopup() {
        this.demoPopup.style.display = 'none';
        document.getElementById('palms-demo-name').value = '';
        document.getElementById('palms-demo-email').value = '';
    }

    async handleDemoSubmission() {
        const name = document.getElementById('palms-demo-name').value.trim();
        const email = document.getElementById('palms-demo-email').value.trim();
        
        if (!name || !email) {
            this.addMessage("Please enter both name and email.", false);
            return;
        }

        this.hideDemoPopup();

        try {
            const response = await fetch(`${this.config.apiUrl}/save_lead`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, email })
            });
            const result = await response.json();
            
            if (!result.success) {
                this.addMessage(result.message, false);
                if (result.message === "Please provide a business email address.") {
                    setTimeout(() => this.showDemoPopup(), 400);
                }
            } else {
                this.addMessage(result.message, false);
            }
        } catch (err) {
            this.addMessage("Error submitting demo request.", false);
        }
    }

    // Public method to remove existing chatbots
    static removeExistingChatbots() {
        // Common chatbot selectors to remove
        const selectors = [
            '[id*="chat"]',
            '[class*="chat"]',
            '[id*="widget"]',
            '[class*="widget"]',
            '[id*="intercom"]',
            '[class*="intercom"]',
            '[id*="zendesk"]',
            '[class*="zendesk"]',
            '[id*="drift"]',
            '[class*="drift"]',
            '[id*="freshchat"]',
            '[class*="freshchat"]',
            'iframe[src*="chat"]',
            'iframe[src*="widget"]'
        ];

        selectors.forEach(selector => {
            try {
                const elements = document.querySelectorAll(selector);
                elements.forEach(element => {
                    // Don't remove our own chatbot
                    if (!element.id.includes('palms-chatbot') && !element.className.includes('palms-chatbot')) {
                        element.remove();
                    }
                });
            } catch (e) {
                console.warn('Could not remove elements with selector:', selector);
            }
        });
    }
}

// Initialize the chatbot when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Remove existing chatbots first
    PalmsChatbotWidget.removeExistingChatbots();
    
    // Initialize PALMS chatbot
    window.palmsChatbot = new PalmsChatbotWidget({
        apiUrl: 'https://your-backend-domain.com', // You'll need to update this
        autoOpen: true,
        autoOpenDelay: 3000
    });
});

// Export for module systems
if (typeof module !== 'undefined' && module.exports) {
    module.exports = PalmsChatbotWidget;
}
