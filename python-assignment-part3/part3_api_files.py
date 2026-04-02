import requests
import json
from datetime import datetime

# ==========================================
# Task 1: File Read & Write Basics
# ==========================================
print("--- Task 1: File Operations ---")

# Part A: Writing and Appending
notes = [
    "Topic 1: Variables store data. Python is dynamically typed.",
    "Topic 2: Lists are ordered and mutable.",
    "Topic 3: Dictionaries store key-value pairs.",
    "Topic 4: Loops automate repetitive tasks.",
    "Topic 5: Exception handling prevents crashes."
]

# Using 'w' mode to create/overwrite the file
with open("python_notes.txt", "w", encoding="utf-8") as f:
    for line in notes:
        f.write(line + "\n")
print("File written successfully.")

# Appending two custom lines
extra_notes = [
    "Topic 6: File I/O allows persistent data storage.",
    "Topic 7: APIs connect your code to the rest of the world."
]
with open("python_notes.txt", "a", encoding="utf-8") as f:
    for line in extra_notes:
        f.write(line + "\n")
print("Lines appended.")

# Part B: Reading and Searching
print("\nReading python_notes.txt:")
line_count = 0
with open("python_notes.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"{i}. {line.strip()}")
        line_count += 1

print(f"Total lines in file: {line_count}")

keyword = input("\nEnter a keyword to search in the notes: ").strip().lower()
found = False
with open("python_notes.txt", "r", encoding="utf-8") as f:
    for line in f:
        if keyword in line.lower():
            print(f"Match found: {line.strip()}")
            found = True
if not found:
    print(f"No lines contained the keyword: '{keyword}'")


# ==========================================
# Task 3 & 4: Helper Function for Logging
# ==========================================
# (I'm defining this early so I can use it in Task 2 & 3)

def log_error(origin, error_msg):
    """Appends a timestamped error message to error_log.txt"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ERROR in {origin}: {error_msg}\n"
    with open("error_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)


# ==========================================
# Task 2 & 3: API Integration & Robust Calls
# ==========================================
print("\n--- Task 2 & 3: API Integration ---")

def fetch_products():
    url = "https://dummyjson.com/products?limit=20"
    try:
        # Using a timeout to prevent the script from hanging
        response = requests.get(url, timeout=5)
        response.raise_for_status() # Check for HTTP errors
        data = response.json()
        products = data.get("products", [])
        
        # Step 1: Displaying Table
        print(f"{'ID':<3} | {'Title':<30} | {'Category':<15} | {'Price':<8} | Rating")
        print("-" * 75)
        for p in products:
            print(f"{p['id']:<3} | {p['title'][:30]:<30} | {p['category']:<15} | ${p['price']:<7} | {p['rating']}")
            
        # Step 2: Filter (Rating >= 4.5) and Sort (Price Desc)
        filtered = [p for p in products if p['rating'] >= 4.5]
        # Sorting using a lambda function for price descending
        filtered.sort(key=lambda x: x['price'], reverse=True)
        
        print("\n--- Highly Rated Products (Sorted by Price Desc) ---")
        for p in filtered:
            print(f"{p['title']} - ${p['price']} (Rating: {p['rating']})")

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
        log_error("fetch_products", "ConnectionError — Network unreachable")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
        log_error("fetch_products", "Timeout — Server took too long")
    except Exception as e:
        print(f"Unexpected error: {e}")
        log_error("fetch_products", str(e))

fetch_products()

# Step 3: Search by Category (Laptops)
print("\n--- Laptops Category ---")
try:
    lap_res = requests.get("https://dummyjson.com/products/category/laptops", timeout=5)
    if lap_res.status_code == 200:
        laptops = lap_res.json().get("products", [])
        for l in laptops:
            print(f"Laptop: {l['title']} | Price: ${l['price']}")
except Exception as e:
    log_error("category_search", str(e))

# Step 4: POST Request (Simulated)
print("\n--- Simulated POST Request ---")
new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}
try:
    post_res = requests.post("https://dummyjson.com/products/add", json=new_product, timeout=5)
    print("Server Response:", post_res.json())
except Exception as e:
    log_error("post_product", str(e))


# ==========================================
# Task 3: Additional Exception Handling
# ==========================================
print("\n--- Task 3: Exception Handling Tests ---")

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print(f"ten / 2 = {safe_divide('ten', 2)}")

def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

print("\nReading python_notes.txt safe:")
read_file_safe("python_notes.txt")
print("\nReading ghost_file.txt safe:")
read_file_safe("ghost_file.txt")

# Part D: Input Validation Loop
print("\n--- Product Lookup Loop ---")
while True:
    user_choice = input("Enter a product ID to look up (1–100), or 'quit' to exit: ").strip().lower()
    
    if user_choice == 'quit':
        break
        
    if user_choice.isdigit():
        prod_id = int(user_choice)
        if 1 <= prod_id <= 100:
            try:
                res = requests.get(f"https://dummyjson.com/products/{prod_id}", timeout=5)
                if res.status_code == 200:
                    p_data = res.json()
                    print(f"Found: {p_data['title']} - ${p_data['price']}")
                elif res.status_code == 404:
                    print("Product not found.")
                    log_error("lookup_product", f"HTTPError — 404 Not Found for product ID {prod_id}")
            except Exception as e:
                print(f"Error during lookup: {e}")
        else:
            print("Please enter a number between 1 and 100.")
    else:
        print("Invalid input. Please enter a numeric ID.")


# ==========================================
# Task 4: Logging Demonstration
# ==========================================
print("\n--- Task 4: Triggering Log Entries ---")

# 1. Trigger ConnectionError
try:
    print("Attempting to connect to a fake URL...")
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=2)
except requests.exceptions.ConnectionError as e:
    log_error("fetch_products", f"ConnectionError — {str(e)}")
    print("Connection error logged.")

# 2. Trigger 404 (Handled in loop above, but doing one manually here)
print("Requesting non-existent product ID 999...")
bad_res = requests.get("https://dummyjson.com/products/999")
if bad_res.status_code != 200:
    log_error("lookup_product", f"HTTPError — {bad_res.status_code} Not Found for product ID 999")
    print("404 error logged.")

# Final check of the error log
print("\n--- Contents of error_log.txt ---")
try:
    with open("error_log.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Log file not created yet.")