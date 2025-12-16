# 💊 Pharma Sales Terminal

A simple **Python-based inventory and sales management system** for pharmacies.  
This terminal application allows you to manage drug inventory, record sales, and generate sales reports with persistent storage using text files.

---

## ✨ Features
- 📦 **Inventory Management**
  - Add new drugs with price and stock quantity
  - Save and load inventory from `inventory.txt`
- 🔍 **Check Stock**
  - View current inventory with prices and available stock
- 💵 **Sales Management**
  - Record sales transactions
  - Automatically update stock after each sale
  - Log sales in `sales.log` with timestamp
- 📊 **Sales Report**
  - Generate and view complete sales history
- 🖥️ **Interactive Menu**
  - Easy-to-use terminal interface

---

## 🛠️ Requirements
- Python 3.x
- No external libraries required (uses only Python standard library)

---

## 🚀 Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/pharma-sales-terminal.git
   cd pharma-sales-terminal
   ```

2. Run the program:
   ```bash
   python pharma_terminal.py
   ```

3. Use the interactive menu:
   ```
   ==== Pharma Sales Terminal ====
   1. Check Stock
   2. Add Sale
   3. Sales Report
   4. Add Inventory
   5. Exit
   ```

---

## 📂 File Structure
```
pharma-sales-terminal/
│
├── pharma_terminal.py   # Main program
├── inventory.txt        # Stores inventory data (auto-created)
├── sales.log            # Stores sales history (auto-created)
└── README.md            # Project documentation
```

---

## 📝 Example Workflow
1. Add inventory:
   ```
   Enter number of drugs to add: 2
   Drug name: Paracetamol
   Price per unit: 10
   Stock quantity: 50
   Drug name: Amoxicillin
   Price per unit: 25
   Stock quantity: 30
   ```

2. Check stock:
   ```
   --- Current Inventory ---
   Paracetamol | Price: ₹10.0 | Stock: 50
   Amoxicillin | Price: ₹25.0 | Stock: 30
   ```

3. Add sale:
   ```
   Enter drug name: Paracetamol
   Enter quantity: 5
   Sale successful! Total ₹50.0
   ```

4. Generate sales report:
   ```
   --- Sales Report ---
   2025-12-16 10:30:00 | Paracetamol | Qty:5 | Total: Rs.50.0
   ```

---

## ⚠️ Notes
- `inventory.txt` and `sales.log` are created automatically if they don’t exist.
- Ensure you run the script in the same directory as these files for proper functioning.

---

## 📜 License
This project is licensed under the MIT License.  
Feel free to use, modify, and distribute.

---

## 🤝 Contributing
Pull requests are welcome! If you’d like to add new features (like tax calculation, multi-item sales, or CSV export), feel free to fork and improve.
