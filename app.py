import json
import csv
import os

def main():
    # 1. Attempt to load products.json
    filename = "products.json"
    
    if os.path.exists(filename):
        with open(filename, "r") as f:
            try:
                products = json.load(f)
            except json.JSONDecodeError:
                products = {}
    else:
        products = {}

    while True:
        print("\n--- PRODUCT MANAGER ---")
        print("1. View Products (Adds 7 items if empty)")
        print("2. Add Product")
        print("3. Update Price")
        print("4. Save & Exit")
        
        choice = input("Select an option (1-4): ")

        if choice == "1":
            # If the list is empty, generate exactly 7 products
            if not products:
                print("\nList is empty! Generating 7 starter products...")
                starter_items = [
                    ("Laptop", 999.99),
                    ("Mouse", 25.50),
                    ("Keyboard", 45.00),
                    ("Monitor", 150.00),
                    ("Webcam", 60.00),
                    ("Headphones", 80.00),
                    ("USB Cable", 12.99)
                ]
                for name, price in starter_items:
                    products[name] = f"{price:.2f}"
                print("Done! 7 products added.")

            print("\n--- Current Inventory ---")
            for name, price in products.items():
                print(f"- {name}: ${price}")
            print("-------------------------")

        elif choice == "2":
            name = input("Enter product name: ")
            price = input("Enter product price: ")
            products[name] = price
            print(f"Added {name}!")

        elif choice == "3":
            name = input("Enter the product name to update: ")
            if name in products:
                new_price = input(f"Enter new price for {name}: ")
                products[name] = new_price
                print("Price updated!")
            else:
                print("Product not found.")

        elif choice == "4":
            # Save the dictionary back to products.json
            with open(filename, "w") as f:
                json.dump(products, f, indent=4)
            
            # Export to products.csv
            with open("products.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Product Name", "Price"])
                for name, price in products.items():
                    writer.writerow([name, price])
            
            print(f"Success! Saved {len(products)} items.")
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please pick 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()