"""
Mock Database for ShopAssist
This file simulates a real database with products, orders, and users.
In a real app, this would be a SQL database.
"""

# 1. Product Database
PRODUCTS = {
    "shoes": [
        {"id": "p1", "name": "SpeedRunner 2000", "color": "Blue", "sizes": [8, 9, 10, 11], "price": 89.99, "stock": 15},
        {"id": "p2", "name": "Classic Loafers", "color": "Brown", "sizes": [9, 10], "price": 59.99, "stock": 4},
        {"id": "p3", "name": "Hiking Boots", "color": "Black", "sizes": [8, 9, 10, 11, 12], "price": 120.00, "stock": 20},
        {"id": "p4", "name": "Canvas Sneakers", "color": "White", "sizes": [7, 8, 9], "price": 45.00, "stock": 30},
    ],
    "electronics": [
        {"id": "e1", "name": "BassPro Wireless Headphones", "color": "Black", "price": 49.99, "battery_life": "20 hours", "stock": 50},
        {"id": "e2", "name": "SmartWatch Gen 4", "color": "Silver", "price": 199.99, "features": ["Heart Rate", "GPS"], "stock": 10},
        {"id": "e3", "name": "4K Action Camera", "color": "Black", "price": 299.00, "waterproof": "Yes", "stock": 5},
        {"id": "e4", "name": "Bluetooth Speaker Mini", "color": "Red", "price": 25.99, "stock": 100},
    ],
    "clothing": [
        {"id": "c1", "name": "Vintage Denim Jacket", "sizes": ["S", "M", "L", "XL"], "price": 75.00, "stock": 8},
        {"id": "c2", "name": "Basic Cotton T-Shirt", "colors": ["White", "Black", "Navy"], "price": 15.00, "stock": 200},
        {"id": "c3", "name": "Yoga Leggings", "color": "Purple", "sizes": ["XS", "S", "M"], "price": 35.00, "stock": 25},
    ],
    "home": [
        {"id": "h1", "name": "Smart Coffee Maker", "type": "Kitchen", "price": 150.00, "stock": 12},
        {"id": "h2", "name": "Robot Vacuum 3000", "type": "Cleaning", "price": 249.99, "stock": 3},
    ]
}

# 2. Order Database
# Simulates order tracking data
ORDERS = {
    "ORD-123": {"status": "Shipped", "delivery_date": "2023-10-25", "items": ["SpeedRunner 2000"], "location": "Transit Hub A"},
    "ORD-456": {"status": "Processing", "delivery_date": "TBD", "items": ["SmartWatch Gen 4"], "issue": "Awaiting Stock"},
    "ORD-789": {"status": "Delivered", "delivery_date": "2023-10-20", "items": ["Hiking Boots"], "pod": "Signed by Gatekeeper"},
    "ORD-999": {"status": "Cancelled", "reason": "Payment Failed", "items": ["BassPro Wireless"]},
    "ORD-555": {"status": "Out for Delivery", "driver": "Mike", "eta": "2:00 PM Today", "items": ["Robot Vacuum 3000"]},
    "ORD-777": {"status": "Returned", "refund_status": "Processed", "amount": "$45.00", "items": ["Canvas Sneakers"]},
    "ORD-888": {"status": "Delayed", "reason": "Weather Conditions", "new_eta": "2023-10-30", "items": ["Vintage Denim Jacket"]}
}

# 3. User Database (for Authentication)
# Format: username: password
USERS = {
    "admin": "admin123",
    "demo": "demo123",
    "avinash": "shop123",
    "tester": "test1234"
}

def get_product_context():
    """Convert product database to a string for the AI to read"""
    context = "CURRENT PRODUCT INVENTORY:\n"
    for category, items in PRODUCTS.items():
        context += f"\n--- {category.upper()} ---\n"
        for item in items:
            # Format product details nicely
            details = ", ".join([f"{k}: {v}" for k, v in item.items() if k not in ['id', 'name']])
            context += f"- {item['name']} (ID: {item['id']}) | {details}\n"
    return context

def get_order_status(order_id):
    """Simulate a database lookup for order status"""
    order_id = order_id.upper().strip()
    if order_id in ORDERS:
        return ORDERS[order_id]
    return None
