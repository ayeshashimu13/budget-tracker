"""
What's in My Cart? - Personal Spending Analyzer
================================================
A Python-based personal budget tracker that analyzes spending patterns.
Built by: Ayesha Shimu
Skills demonstrated: File handling (CSV), dictionaries, loops, functions,
                     f-strings, math, datetime, try/except
"""

import csv
import os
from datetime import datetime
from math import ceil

# ============================================================
# FILE HANDLING - Reading and Writing CSV
# ============================================================

DATA_FILE = "expenses.csv"

def create_data_file():
    """Creates the CSV file with headers if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Item", "Category", "Amount"])
        print("Created new expenses file! Ready to track your spending.\n")

def load_expenses():
    """Reads all expenses from the CSV file and returns them as a list of dictionaries."""
    expenses = []
    try:
        with open(DATA_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["Amount"] = float(row["Amount"])
                expenses.append(row)
    except FileNotFoundError:
        print("No expenses file found. Creating one for you...")
        create_data_file()
    return expenses

def save_expense(date, item, category, amount):
    """Appends a single expense to the CSV file."""
    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, item, category, amount])

# ============================================================
# ADDING EXPENSES
# ============================================================

CATEGORIES = [
    "Food & Drinks",
    "Transport",
    "Shopping",
    "Skincare & Beauty",
    "Entertainment",
    "Bills & Utilities",
    "Education",
    "Health",
    "Travel",
    "Other"
]

def add_expense():
    """Lets the user log a new expense with date, item, category, and amount."""
    print("\n--- Add New Expense ---\n")

    # Get date
    date_input = input("Date (DD-MM-YYYY) or press Enter for today: ").strip()
    if date_input == "":
        date = datetime.now().strftime("%d-%m-%Y")
        print(f"  Using today's date: {date}")
    else:
        try:
            datetime.strptime(date_input, "%d-%m-%Y")
            date = date_input
        except ValueError:
            print("  Invalid date format! Using today's date instead.")
            date = datetime.now().strftime("%d-%m-%Y")

    # Get item name
    item = input("What did you spend on? ").strip()
    if item == "":
        print("  Item name can't be empty!")
        return

    # Get category
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")

    try:
        cat_choice = int(input("\nPick a category number: "))
        if 1 <= cat_choice <= len(CATEGORIES):
            category = CATEGORIES[cat_choice - 1]
        else:
            print("  Invalid choice. Using 'Other'.")
            category = "Other"
    except ValueError:
        print("  Invalid input. Using 'Other'.")
        category = "Other"

    # Get amount
    try:
        amount = float(input("Amount spent (DKK): "))
        if amount <= 0:
            print("  Amount must be positive!")
            return
    except ValueError:
        print("  Invalid amount!")
        return

    # Save it
    save_expense(date, item, category, amount)
    print(f"\n  Saved: {item} | {category} | DKK {amount:.2f} on {date}")

# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def view_all_expenses():
    """Displays all recorded expenses in a neat table format."""
    expenses = load_expenses()

    if not expenses:
        print("\n  No expenses recorded yet. Start adding some!")
        return

    print("\n--- All Your Expenses ---\n")
    print(f"  {'Date':<14} {'Item':<25} {'Category':<20} {'Amount (DKK)':>12}")
    print(f"  {'-'*14} {'-'*25} {'-'*20} {'-'*12}")

    total = 0
    for exp in expenses:
        print(f"  {exp['Date']:<14} {exp['Item']:<25} {exp['Category']:<20} {exp['Amount']:>12.2f}")
        total += exp["Amount"]

    print(f"\n  {'TOTAL':>61} {total:>12.2f}")
    print(f"\n  You have {len(expenses)} expenses recorded.")

def analyze_by_category():
    """Shows spending breakdown by category - which category eats your wallet the most!"""
    expenses = load_expenses()

    if not expenses:
        print("\n  No expenses to analyze yet!")
        return

    # Count spending per category using a dictionary
    category_totals = {}
    for exp in expenses:
        cat = exp["Category"]
        if cat in category_totals:
            category_totals[cat] += exp["Amount"]
        else:
            category_totals[cat] = exp["Amount"]

    # Sort by amount (highest first)
    sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)

    total_spending = sum(category_totals.values())

    print("\n--- Spending by Category ---\n")
    print(f"  {'Category':<22} {'Amount (DKK)':>12} {'Percentage':>12}  Visual")
    print(f"  {'-'*22} {'-'*12} {'-'*12}  {'-'*20}")

    for cat, amount in sorted_categories:
        percentage = (amount / total_spending) * 100
        bar = "█" * ceil(percentage / 5)  # Visual bar chart
        print(f"  {cat:<22} {amount:>12.2f} {percentage:>11.1f}%  {bar}")

    print(f"\n  Total spending: DKK {total_spending:.2f}")
    print(f"\n  Biggest category: {sorted_categories[0][0]} "
          f"(DKK {sorted_categories[0][1]:.2f})")

def analyze_daily_average():
    """Calculates your average daily spending."""
    expenses = load_expenses()

    if not expenses:
        print("\n  No expenses to analyze yet!")
        return

    # Get unique dates
    unique_dates = set()
    total = 0
    for exp in expenses:
        unique_dates.add(exp["Date"])
        total += exp["Amount"]

    num_days = len(unique_dates)
    average = total / num_days

    print("\n--- Daily Spending Summary ---\n")
    print(f"  Total spent: DKK {total:.2f}")
    print(f"  Days tracked: {num_days}")
    print(f"  Average daily spending: DKK {average:.2f}")

    # Find highest and lowest spending days
    daily_totals = {}
    for exp in expenses:
        date = exp["Date"]
        if date in daily_totals:
            daily_totals[date] += exp["Amount"]
        else:
            daily_totals[date] = exp["Amount"]

    highest_day = max(daily_totals.items(), key=lambda x: x[1])
    lowest_day = min(daily_totals.items(), key=lambda x: x[1])

    print(f"\n  Most expensive day: {highest_day[0]} (DKK {highest_day[1]:.2f})")
    print(f"  Cheapest day: {lowest_day[0]} (DKK {lowest_day[1]:.2f})")

def analyze_monthly_trends():
    """Shows spending trends by month - spot which months hit your wallet hardest."""
    expenses = load_expenses()

    if not expenses:
        print("\n  No expenses to analyze yet!")
        return

    # Group by month
    monthly_totals = {}
    for exp in expenses:
        try:
            date_obj = datetime.strptime(exp["Date"], "%d-%m-%Y")
            month_key = date_obj.strftime("%B %Y")  # e.g., "March 2026"
            if month_key in monthly_totals:
                monthly_totals[month_key] += exp["Amount"]
            else:
                monthly_totals[month_key] = exp["Amount"]
        except ValueError:
            continue

    print("\n--- Monthly Spending Trends ---\n")
    print(f"  {'Month':<20} {'Amount (DKK)':>12}  Visual")
    print(f"  {'-'*20} {'-'*12}  {'-'*20}")

    max_amount = max(monthly_totals.values()) if monthly_totals else 1

    for month, amount in monthly_totals.items():
        bar_length = ceil((amount / max_amount) * 20)
        bar = "█" * bar_length
        print(f"  {month:<20} {amount:>12.2f}  {bar}")

    if len(monthly_totals) > 1:
        avg_monthly = sum(monthly_totals.values()) / len(monthly_totals)
        most_expensive = max(monthly_totals.items(), key=lambda x: x[1])
        print(f"\n  Average monthly spending: DKK {avg_monthly:.2f}")
        print(f"  Most expensive month: {most_expensive[0]} (DKK {most_expensive[1]:.2f})")

def search_expenses():
    """Search for specific expenses by keyword."""
    expenses = load_expenses()

    if not expenses:
        print("\n  No expenses to search!")
        return

    keyword = input("\nSearch for (item name or category): ").strip().lower()

    results = []
    for exp in expenses:
        if keyword in exp["Item"].lower() or keyword in exp["Category"].lower():
            results.append(exp)

    if not results:
        print(f"\n  No expenses found matching '{keyword}'")
        return

    print(f"\n--- Search Results for '{keyword}' ---\n")
    print(f"  {'Date':<14} {'Item':<25} {'Category':<20} {'Amount (DKK)':>12}")
    print(f"  {'-'*14} {'-'*25} {'-'*20} {'-'*12}")

    total = 0
    for exp in results:
        print(f"  {exp['Date']:<14} {exp['Item']:<25} {exp['Category']:<20} {exp['Amount']:>12.2f}")
        total += exp["Amount"]

    print(f"\n  Found {len(results)} expense(s) totaling DKK {total:.2f}")

# ============================================================
# SAMPLE DATA - For demonstration purposes
# ============================================================

def load_sample_data():
    """Loads sample expenses so you can see the analyzer in action right away."""
    sample_expenses = [
        ("01-03-2026", "Shawarma at Norreport", "Food & Drinks", 75),
        ("01-03-2026", "Rejsekort top-up", "Transport", 200),
        ("02-03-2026", "Cerave Cleanser", "Skincare & Beauty", 120),
        ("02-03-2026", "Python course on Udemy", "Education", 95),
        ("03-03-2026", "Coffee at Lagkagehuset", "Food & Drinks", 55),
        ("03-03-2026", "Netflix subscription", "Entertainment", 99),
        ("05-03-2026", "Netto grocery haul", "Food & Drinks", 350),
        ("05-03-2026", "S-tog monthly pass", "Transport", 400),
        ("07-03-2026", "Zara winter jacket", "Shopping", 600),
        ("07-03-2026", "Sunscreen SPF 50", "Skincare & Beauty", 150),
        ("10-03-2026", "Hotdog from street cart", "Food & Drinks", 40),
        ("10-03-2026", "Electricity bill", "Bills & Utilities", 800),
        ("12-03-2026", "The Ordinary serum", "Skincare & Beauty", 130),
        ("15-03-2026", "Lunch with Jawad", "Food & Drinks", 180),
        ("15-03-2026", "Bus fare", "Transport", 24),
        ("18-03-2026", "Internet bill", "Bills & Utilities", 250),
        ("20-03-2026", "Niacinamide toner", "Skincare & Beauty", 95),
        ("20-03-2026", "Bubble tea at Tiger", "Food & Drinks", 65),
        ("22-03-2026", "Earrings from Magasin", "Shopping", 200),
        ("24-03-2026", "IELTS prep book", "Education", 250),
    ]

    print("\n  Loading sample data...")
    for date, item, category, amount in sample_expenses:
        save_expense(date, item, category, amount)
    print(f"  Added {len(sample_expenses)} sample expenses!")
    print("  Now try the analysis options to see the magic!\n")

# ============================================================
# MAIN MENU
# ============================================================

def show_menu():
    """Displays the main menu."""
    print("\n" + "=" * 50)
    print("  What's in My Cart? - Spending Analyzer")
    print("  by Ayesha Shimu")
    print("=" * 50)
    print()
    print("  1. Add new expense")
    print("  2. View all expenses")
    print("  3. Analyze by category")
    print("  4. Daily average spending")
    print("  5. Monthly trends")
    print("  6. Search expenses")
    print("  7. Load sample data (for demo)")
    print("  8. Exit")
    print()

def main():
    """Main function that runs the program."""
    create_data_file()

    print("\n  Welcome to 'What's in My Cart?' ")
    print("  Your personal spending analyzer!\n")

    while True:
        show_menu()
        choice = input("  Pick an option (1-8): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            analyze_by_category()
        elif choice == "4":
            analyze_daily_average()
        elif choice == "5":
            analyze_monthly_trends()
        elif choice == "6":
            search_expenses()
        elif choice == "7":
            load_sample_data()
        elif choice == "8":
            print("\n  Thanks for tracking your spending, Ayesha!")
            print("  Remember: awareness is the first step to saving!\n")
            break
        else:
            print("\n  Invalid option! Pick a number between 1-8.")

if __name__ == "__main__":
    main()
