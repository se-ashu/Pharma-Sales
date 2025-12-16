import datetime

inventory = {}
INVENTORY_FILE = "inventory.txt"


# ---------------- LOAD INVENTORY FROM FILE ----------------
def load_inventory():
    try:
        with open(INVENTORY_FILE, "r") as file:
            for line in file:
                name, price, stock = line.strip().split(",")
                inventory[name] = {
                    "price": float(price),
                    "stock": int(stock)
                }
    except FileNotFoundError:
        pass   # file not found is OK first time


# ---------------- SAVE INVENTORY TO FILE ----------------
def save_inventory():
    with open(INVENTORY_FILE, "w") as file:
        for name, details in inventory.items():
            file.write(f"{name},{details['price']},{details['stock']}\n")


# ---------------- CREATE / ADD INVENTORY ----------------
def create_inventory():
    try:
        n = int(input("Enter number of drugs to add: "))

        for i in range(n):
            print(f"\nEnter details for drug {i+1}")
            name = input("Drug name: ").strip()
            price = float(input("Price per unit: "))
            stock = int(input("Stock quantity: "))

            if price <= 0 or stock < 0:
                raise ValueError("Invalid price or stock")

            inventory[name] = {"price": price, "stock": stock}

        save_inventory()
        print("\nInventory saved successfully!")

    except ValueError as e:
        print("Error:", e)


# ---------------- CHECK STOCK ----------------
def check_stock():
    if not inventory:
        print("\nInventory is empty.")
        return

    print("\n--- Current Inventory ---")
    for drug, details in inventory.items():
        print(f"{drug} | Price: ₹{details['price']} | Stock: {details['stock']}")


# ---------------- ADD SALE ----------------
def add_sale():
    try:
        drug = input("Enter drug name: ").strip()

        if drug not in inventory:
            raise ValueError("Drug not found")

        qty = int(input("Enter quantity: "))

        if qty <= 0:
            raise ValueError("Quantity must be > 0")

        if inventory[drug]["stock"] < qty:
            raise ValueError("Insufficient stock")

        total = inventory[drug]["price"] * qty
        inventory[drug]["stock"] -= qty
        save_inventory()

        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("sales.log", "a") as f:
            f.write(f"{time} | {drug} | Qty:{qty} | Total: Rs.{total}\n")


        print(f"Sale successful! Total ₹{total}")

    except ValueError as e:
        print("Error:", e)


# ---------------- SALES REPORT ----------------
def generate_report():
    print("\n--- Sales Report ---")
    try:
        with open("sales.log", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No sales recorded yet.")


# ---------------- MAIN MENU ----------------
def main():
    load_inventory()

    while True:
        print("\n==== Pharma Sales Terminal ====")
        print("1. Check Stock")
        print("2. Add Sale")
        print("3. Sales Report")
        print("4. Add Inventory")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            check_stock()
        elif choice == "2":
            add_sale()
        elif choice == "3":
            generate_report()
        elif choice == "4":
            create_inventory()
        elif choice == "5":
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice")


main()
