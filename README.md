# ShopAssist — Basic E-commerce Q&A ChatBot

## What This Chatbot Does

ShopAssist is a simple chatbot that helps users with common e-commerce questions using **Real-Time Data**.

## ✨ Features

1.  **Real Product Database** (Mock)
    - Ask about specific products like "SpeedRunner 2000" or "SmartWatch".
    - It knows prices, stock, and colors.
2.  **Order Tracking**
    - Enter an Order ID (e.g., `ORD-123`) to see real status.
3.  **User Authentication**
    - Secure login required to access the bot.
4.  **History Storage**
    - Chats are saved to `chat_history.log` for record-keeping.
5.  **Smart Answers**
    - Uses context from the database, not just made-up AI answers.

## Project Structure

```
shopassist-chatbot/
│
├── main.py              # Chatbot with Auth & Logic
├── mock_data.py         # The "Database" (Products/Orders/Users)
├── test_full_system.py  # Automated Test Script
├── chat_history.log     # Persistent Chat Logs (Created on run)
├── requirements.txt
└── README.md
```

## How to Run It

### Prerequisites

```bash
pip install -r requirements.txt
```

### Step 1: Run the Chatbot

```bash
python main.py
```

### Step 2: Login

Open the URL shown in the terminal (e.g., `http://localhost:7860`).
Use these credentials:

| Username | Password | Role |
|----------|----------|------|
| **demo** | **demo123** | User |
| **admin** | **admin123** | Admin |
| **tester** | **test1234** | QA |

### Step 3: Test Real Data

**Try these specific queries:**
- "How much is the SmartWatch?" (Checks DB)
- "Do you have blue shoes in size 11?" (Checks DB inventory)
- "Where is order ORD-123?" (Checks Order DB - Shipped)
- "Status of ORD-555?" (Checks Order DB - Out for Delivery)
- "Track ORD-777" (Checks Order DB - Returned)

## Automated Testing

To verify the system works with a full suite of test cases (Product Lookups, Order Tracking, Error Handling), run:

```bash
python test_full_system.py
```

This will run simulation tests and confirm the bot is behaving correctly.

## Tech Notes

- **Database**: Simulated using `mock_data.py` (Dictionaries).
- **AI Model**: Google Gemini Pro (via `google-generativeai`).
- **UI**: Gradio Blocks.
