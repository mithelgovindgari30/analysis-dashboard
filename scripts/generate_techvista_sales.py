import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

print("Generating TechVista Sales Dataset...")

N_ROWS = 1850
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 5, 31)

cities_data = {
    'Hyderabad': ('Telangana', 'South'),
    'Bengaluru': ('Karnataka', 'South'),
    'Chennai': ('Tamil Nadu', 'South'),
    'Mumbai': ('Maharashtra', 'West'),
    'Delhi': ('Delhi', 'North'),
    'Pune': ('Maharashtra', 'West'),
    'Kolkata': ('West Bengal', 'East')
}

categories = {
    'Laptops & Notebooks': [
        'AI Ultrabook Pro 16"', 'Gaming Beast RTX 5090', 'Creator Laptop M4 Max',
        'Student AI Notebook i5', 'Workstation Xeon AI'
    ],
    'Smartphones & Gadgets': [
        'AI Smartphone Pro Max', 'Smart Glasses AR', 'AI Wearable Health Band',
        'Drone AI Camera', 'Portable AI Projector'
    ],
    'AI & ML Tools': [
        'Local LLM Starter Kit', 'Prompt Engineering Pro', 'Computer Vision Essentials',
        'Multi-Agent Framework', 'RAG Pipeline Builder'
    ],
    'Online Courses & Certifications': [
        'GenAI Mastery Bootcamp', 'Agentic AI Developer Track', 'CV & YOLO Specialization',
        'LLM Engineering Nanodegree', 'Product Analytics for AI'
    ],
    'Accessories & Peripherals': [
        'Mechanical AI Keyboard', '4K AI Monitor 32"', 'Noise-Cancelling AI Headphones',
        'Wireless Charging Pad Pro', 'Ergonomic AI Mouse'
    ]
}

data = []
order_id = 100001

for i in range(N_ROWS):
    order_date = START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))
    ship_date = order_date + timedelta(days=random.randint(1, 10))

    city = random.choice(list(cities_data.keys()))
    state, region = cities_data[city]

    category = random.choice(list(categories.keys()))
    product = random.choice(categories[category])

    unit_price = random.randint(800, 180000)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[70, 15, 8, 5, 2])[0]
    discount = round(random.uniform(0, 35), 1)

    sales = round(unit_price * quantity * (1 - discount / 100), 2)
    profit_margin = random.uniform(0.10, 0.75)
    profit = round(sales * profit_margin, 2)

    row = {
        'Order_ID': f'TV-{order_id}',
        'Order_Date': order_date.strftime('%Y-%m-%d'),
        'Ship_Date': ship_date.strftime('%Y-%m-%d'),
        'Days_to_Ship': (ship_date - order_date).days,
        'Customer_ID': f'CUST-{100000 + i}',
        'Customer_Name': (
            f'{random.choice(["Rohan","Anika","Vihaan","Saanvi","Arjun","Prisha","Reyansh","Aarohi"])} '
            f'{random.choice(["Singh","Reddy","Sharma","Verma","Kumar","Patel"])}'
        ),
        'Customer_Age': random.randint(18, 60),
        'City': city,
        'State': state,
        'Region': region,
        'Product_Category': category,
        'Product_Name': product,
        'Quantity': quantity,
        'Unit_Price_INR': unit_price,
        'Discount_Percent': discount,
        'Sales_INR': sales,
        'Profit_INR': profit,
        'Profit_Margin_Pct': round(profit_margin * 100, 1),
        'Shipping_Cost_INR': random.randint(50, 300),
        'Satisfaction_Rating': round(random.uniform(2.5, 5.0), 1),
        'Payment_Mode': random.choice(['UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'Cash on Delivery']),
        'Order_Month': order_date.strftime('%Y-%m'),
        'Order_Year': order_date.year
    }

    data.append(row)
    order_id += 1

df = pd.DataFrame(data)
df.to_csv('techvista_sales_2025_2026.csv', index=False)

print(f"Dataset generated: {len(df)} rows")
print(f"Total Sales: ₹{df['Sales_INR'].sum():,.0f}")
print("Saved as: techvista_sales_2025_2026.csv")