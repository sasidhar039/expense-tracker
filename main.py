import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
import os, datetime

CSV_FILE = "expenses.csv"
BUDGET = 5000

def load_data():
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=["Date","Category","Description","Amount"])
        df.to_csv(CSV_FILE, index=False)
    return pd.read_csv(CSV_FILE)

def add_expense():
    date = str(datetime.date.today())
    category = input("Category (Food/Travel/Bills/Shopping/Other): ")
    desc = input("Description: ")
    amount = float(input("Amount (Rs.): "))
    df = load_data()
    new_row = {"Date": date, "Category": category, "Description": desc, "Amount": amount}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    print(f"Added Rs.{amount} for {category}")

def view_expenses():
    df = load_data()
    if df.empty:
        print("No expenses yet.")
        return
    print("\n--- All Expenses ---")
    print(df.to_string(index=True))
    total = df["Amount"].sum()
    print(f"\nTotal Spent: Rs.{total:.2f}")
    if total > BUDGET:
        print(f"ALERT: You exceeded your budget of Rs.{BUDGET}!")
    else:
        print(f"Rs.{BUDGET - total:.2f} remaining in budget")

def show_chart():
    df = load_data()
    if df.empty:
        print("No data to chart.")
        return
    category_totals = df.groupby("Category")["Amount"].sum()
    plt.figure(figsize=(7, 5))
    plt.pie(category_totals, labels=category_totals.index, autopct="%1.1f%%", startangle=140)
    plt.title("Spending by Category")
    plt.savefig("chart.png")
    plt.show()
    print("Chart saved as chart.png")

def export_pdf():
    df = load_data()
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt="Expense Report", ln=True, align="C")
    pdf.ln(5)
    pdf.set_font("Arial", size=11)
    for _, row in df.iterrows():
        line = f"{row['Date']} | {row['Category']} | {row['Description']} | Rs.{row['Amount']}"
        pdf.cell(200, 8, txt=line, ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", style="B", size=12)
    pdf.cell(200, 8, txt=f"Total: Rs.{df['Amount'].sum():.2f}", ln=True)
    pdf.output("report.pdf")
    print("PDF saved as report.pdf")

def main():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Chart")
        print("4. Export PDF Report")
        print("5. Exit")
        choice = input("Choose (1-5): ")
        if choice == "1": add_expense()
        elif choice == "2": view_expenses()
        elif choice == "3": show_chart()
        elif choice == "4": export_pdf()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")

if __name__ == "__main__":
    main()