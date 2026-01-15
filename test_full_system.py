"""
Test Script for ShopAssist
This script simulates user interactions to verify the chatbot's logic
handling real data, mock database lookups, and order tracking.
"""

import sys
import mock_data
from main import chat_logic
import gradio as gr

# Mock Request object for Auth
class MockRequest:
    def __init__(self, username):
        self.username = username

def run_test_scenario(scenarios):
    print("Starting tests...")
    
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("="*60 + "\n")
        f.write("RUNNING SHOPASSIST FULL SYSTEM TEST\n")
        f.write("="*60 + "\n")
        
        passed = 0
        failed = 0
        
        request = MockRequest("tester")
        
        for i, test in enumerate(scenarios, 1):
            f.write(f"\nTest {i}: {test['description']}\n")
            f.write(f"Input: '{test['input']}'\n")
            print(f"Running Test {i}: {test['description']}")
            
            # Initialize empty history
            history = []
            
            try:
                # Call the actual logic from main.py
                updated_history, _ = chat_logic(test['input'], history, request)
                
                # Check for empty history returned on error logic
                if not updated_history:
                     f.write("RESULT: FAILED (No history returned)\n")
                     failed += 1
                     continue

                # extract bot response
                bot_response = updated_history[-1][1]
                f.write(f"Bot Output: {bot_response.strip()}\n")
                
                # Basic assertion
                if any(k.lower() in bot_response.lower() for k in test['expected_keywords']):
                    f.write("RESULT: PASSED\n")
                    passed += 1
                else:
                    f.write("RESULT: FAILED\n")
                    f.write(f"   Expected keywords: {test['expected_keywords']}\n")
                    failed += 1
                    
            except Exception as e:
                f.write(f"RESULT: ERROR: {e}\n")
                print(f"Error in test {i}: {e}")
                failed += 1
                
        f.write("\n" + "="*60 + "\n")
        f.write(f"TEST RESULTS: {passed} Passed, {failed} Failed\n")
        f.write("="*60 + "\n")
        
    print(f"Test complete. Results written to report.txt")

# Define Test Scenarios
scenarios = [
    # 1. Product Lookups
    {
        "description": "Check stock of existing product (Shoes)",
        "input": "Do you have SpeedRunner 2000 in stock?",
        "expected_keywords": ["SpeedRunner", "15", "stock", "yes"]
    },
    {
        "description": "Check Home Appliance Price",
        "input": "How much is the Robot Vacuum?",
        "expected_keywords": ["249.99"]
    },
    {
        "description": "Check Clothing Details",
        "input": "What colors does the Basic Cotton T-Shirt come in?",
        "expected_keywords": ["White", "Black", "Navy"]
    },
    {
        "description": "Query missing product",
        "input": "Do you sell washing machines?",
        "expected_keywords": ["don't", "carry", "not", "sorry", "doesn't seem"] 
    },
    
    # 2. Order Tracking
    {
        "description": "Track Delivered Order",
        "input": "Where is my order ORD-789?",
        "expected_keywords": ["Delivered", "2023-10-20"]
    },
    {
        "description": "Track Delayed Order",
        "input": "Status of ORD-888 please",
        "expected_keywords": ["Delayed", "Weather"]
    },
    {
        "description": "Track Out for Delivery Order",
        "input": "Track ORD-555",
        "expected_keywords": ["Out for Delivery", "Mike", "2:00"]
    },
    {
        "description": "Track Fake Order",
        "input": "Check status of ORD-000",
        "expected_keywords": ["not found", "check", "invalid", "don't have"]
    }
]

if __name__ == "__main__":
    run_test_scenario(scenarios)
