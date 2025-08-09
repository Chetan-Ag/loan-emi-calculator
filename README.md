# Loan EMI Calculator (CLI Tool)

A simple and professional **Loan EMI Calculator** built in Python for fintech purposes.  
This command-line tool calculates the **monthly EMI** (Equated Monthly Installment) for a loan and generates an **amortization schedule**.

---

## 📌 Features
- Calculate EMI for any loan amount, interest rate, and tenure.
- Generate a **month-by-month amortization schedule**.
- Save the full schedule to a **CSV file**.
- Simple **Command-Line Interface (CLI)**.

---

## 📂 Project Structure
```
Loan-EMI-Calculator/
│── calculator.py      # Functions to calculate EMI and generate schedule
│── utils.py           # Helper functions (e.g., save to CSV)
│── main.py            # Main CLI entry point
│── README.md          # Project documentation
│── Schedules/              # Folder to store generated schedules
```
---

## ⚙️ Installation

1. Install dependencies:
```bash
pip install pandas
```

---

## 🚀 Usage
Run the CLI tool:
```bash
python main.py
```
Example:
```
=== Loan EMI Calculator ===

Enter loan amount: 100000  
Enter annual interest rate (%): 10  
Enter loan tenure (in years): 5  

Your monthly EMI: ₹2124.70

Amortization Schedule (First 5 Months):
   Month      EMI  Principal Paid  Interest Paid   Balance
0      1  2124.70         1241.37         883.33  98758.63
1      2  2124.70         1251.72         872.98  97506.91
...
```

---

## 📝 Example Output File
If you choose to save the schedule, it will be stored as:
```
Schedules/emi_schedule.csv
```

---

## 📄 License
This project is licensed under the **MIT License** - you are free to use, modify, and distribute.

---

## 🤝 Contributing
Pull requests are welcome! If you have suggestions for improvements, open an issue or submit a PR.

---

## 💡 Author
Developed by **Chetan Kumar**  
📧 Contact: flamekaizer072@gmail.com
