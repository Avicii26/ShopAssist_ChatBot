"""
ShopAssist - Basic E-commerce Q&A ChatBot
Powered by Google Gemini API & Gradio

Features:
- Real product data (mock)
- Order tracking lookup
- User authentication
- Chat history logging
"""

import google.generativeai as genai
import gradio as gr
import os
import datetime
import json
import mock_data  # Import our 'database'

# Configuration
GEMINI_API_KEY = "AIzaSyALtrDZFOqRlgNLHwdYlk52G9ZRPkvK2cE"
HISTORY_FILE = "chat_history.log"

def initialize_gemini():
    """Initialize Gemini with data-aware system prompt"""
    genai.configure(api_key=GEMINI_API_KEY)
    
    # Inject database data directly into the system prompt (RAG-lite)
    product_data = mock_data.get_product_context()
    
    system_prompt = f"""You are ShopAssist, a helpful e-commerce support bot.
    
    1. USE THIS REAL DATA TO ANSWER QUESTIONS:
    {product_data}
    
    2. FOR ORDER TRACKING:
    If a user asks about an order, ask for their Order ID (e.g., ORD-123).
    Rest assured you can check the status if they provide the ID.
    
    3. GENERAL RULES:
    - Be polite and helpful.
    - If a product isn't in the list above, say we don't carry it.
    - Keep answers concise.
    """
    
    model = genai.GenerativeModel(
        model_name='gemini-pro',
        system_instruction=system_prompt
    )
    return model

def save_chat_history(user, message, response):
    """Save chat logs to a file (Simulating DB storage)"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = {
        "timestamp": timestamp,
        "user": user,
        "message": message,
        "response": response
    }
    
    try:
        with open(HISTORY_FILE, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        print(f"Error saving history: {e}")

def chat_logic(message, history, request: gr.Request):
    """
    Main chat logic with simple tool simulation
    """
    # 1. Get current user (from Auth)
    if request:
        username = request.username
    else:
        username = "guest"
        
    model = initialize_gemini()
    
    # 2. Check for "Order Tracking" intent (Manual Tool Use)
    # If the user mentions an Order ID pattern like ORD-XXX, let's look it up
    # and inject the specific order info into the prompt for this turn.
    additional_context = ""
    words = message.upper().split()
    for word in words:
        if word.startswith("ORD-"):
            # Verify clean ID
            clean_id = word.strip(".,!?")
            order_info = mock_data.get_order_status(clean_id)
            if order_info:
                additional_context = f"\n[SYSTEM: Found Order Data for {clean_id}: {order_info}]"
            else:
                additional_context = f"\n[SYSTEM: Order ID {clean_id} NOT found in database]"
            break

    try:
        # 3. Generate Response
        full_prompt = message + additional_context
        response = model.generate_content(full_prompt)
        bot_reply = response.text
        
        # 4. Save to History
        save_chat_history(username, message, bot_reply)
        
        history.append((message, bot_reply))
        return history, ""
        
    except Exception as e:
        err = f"Error: {str(e)}"
        history.append((message, err))
        return history, ""

def create_interface():
    with gr.Blocks(theme=gr.themes.Soft(), title="ShopAssist Pro") as app:
        gr.Markdown("# 🛍️ ShopAssist - Intelligent Support")
        gr.Markdown("Logged in using **secure authentication**. Accessing **real-time product DB**.")
        
        chatbot = gr.Chatbot(height=400)
        msg = gr.Textbox(label="Message details", placeholder="Ask about products or enter Order ID (e.g. ORD-123)...")
        
        with gr.Row():
            submit = gr.Button("Send", variant="primary")
            clear = gr.Button("Clear")
            
        gr.Examples(
            ["Do you have blue running shoes?", "Track order ORD-123", "Price of SmartWatch?", "My order ORD-999 status?"],
            inputs=msg
        )
        
        msg.submit(chat_logic, [msg, chatbot], [chatbot, msg])
        submit.click(chat_logic, [msg, chatbot], [chatbot, msg])
        clear.click(lambda: None, None, chatbot, queue=False)
        
    return app

if __name__ == "__main__":
    # Prepare Auth Users
    # Convert dictionary to list of tuples for Gradio
    auth_list = [(u, p) for u, p in mock_data.USERS.items()]
    
    app = create_interface()
    
    print("Starting ShopAssist with Auth & Database...")
    print(f"Users: {list(mock_data.USERS.keys())}")
    
    app.launch(
        auth=auth_list,
        auth_message="Please login to ShopAssist\n(Try: demo / demo123)"
    )
