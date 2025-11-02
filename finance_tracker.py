import csv
from datetime import datetime
import os

# File where transactions will be stored
DATA_FILE = 'transactions.csv'

# Available categories
EXPENSE_CATEGORIES = ['food', 'transport', 'entertainment', 'shopping', 'bills', 'health', 'education', 'other']
INCOME_CATEGORIES = ['salary', 'freelance', 'gift', 'refund', 'other']


def load_transactions():
    """Load all transactions from CSV file"""
    transactions = []
    
    if not os.path.exists(DATA_FILE):
        return transactions
    
    try:
        with open(DATA_FILE, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert amount to float for calculations
                row['amount'] = float(row['amount'])
                transactions.append(row)
        print(f"✓ Loaded {len(transactions)} transactions")
    except Exception as e:
        print(f"Error loading transactions: {e}")
    
    return transactions


def save_transactions(transactions):
    """Save all transactions to CSV file"""
    try:
        with open(DATA_FILE, 'w', newline='') as file:
            if transactions:
                fieldnames = ['date', 'type', 'amount', 'category', 'description']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(transactions)
                print("✓ Transactions saved")
    except Exception as e:
        print(f"Error saving transactions: {e}")


def add_transaction(transactions):
    """Add a new transaction"""
    print("\n--- Add Transaction ---")
    
    # Get transaction type
    while True:
        trans_type = input("Type (income/expense): ").lower().strip()
        if trans_type in ['income', 'expense']:
            break
        print("Please enter 'income' or 'expense'")
    
    # Get amount
    while True:
        try:
            amount = float(input("Amount: $"))
            if amount > 0:
                break
            print("Amount must be positive")
        except ValueError:
            print("Please enter a valid number")
    
    # Get category
    categories = INCOME_CATEGORIES if trans_type == 'income' else EXPENSE_CATEGORIES
    print(f"Categories: {', '.join(categories)}")
    while True:
        category = input("Category: ").lower().strip()
        if category in categories:
            break
        print(f"Please choose from: {', '.join(categories)}")
    
    # Get description
    description = input("Description: ").strip()
    
    # Get date
    date_input = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input:
        try:
            # Validate date format
            datetime.strptime(date_input, '%Y-%m-%d')
            date = date_input
        except ValueError:
            print("Invalid date format. Using today's date.")
            date = datetime.now().strftime('%Y-%m-%d')
    else:
        date = datetime.now().strftime('%Y-%m-%d')
    
    # Create transaction
    transaction = {
        'date': date,
        'type': trans_type,
        'amount': amount,
        'category': category,
        'description': description
    }
    
    transactions.append(transaction)
    save_transactions(transactions)
    print("\n✓ Transaction added successfully!")


def view_summary(transactions):
    """Display total income, expenses, and balance"""
    print("\n--- Financial Summary ---")
    
    if not transactions:
        print("No transactions yet. Start by adding some!")
        return
    
    total_income = 0
    total_expense = 0
    
    for trans in transactions:
        if trans['type'] == 'income':
            total_income += trans['amount']
        else:
            total_expense += trans['amount']
    
    balance = total_income - total_expense
    
    print(f"\nTotal Income:   ${total_income:,.2f}")
    print(f"Total Expenses: ${total_expense:,.2f}")
    print(f"Balance:        ${balance:,.2f}")
    
    if balance < 0:
        print("\n⚠️  Warning: You're spending more than you earn!")


def view_by_category(transactions):
    """Display spending breakdown by category"""
    print("\n--- Spending by Category ---")
    
    expenses = [t for t in transactions if t['type'] == 'expense']
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    # Calculate total per category
    category_totals = {}
    total_expenses = 0
    
    for trans in expenses:
        category = trans['category']
        amount = trans['amount']
        category_totals[category] = category_totals.get(category, 0) + amount
        total_expenses += amount
    
    # Sort by amount (highest first)
    sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
    
    print(f"\nTotal Expenses: ${total_expenses:,.2f}\n")
    
    for category, amount in sorted_categories:
        percentage = (amount / total_expenses) * 100
        print(f"{category.capitalize():15} ${amount:8,.2f}  ({percentage:5.1f}%)")


def monthly_report(transactions):
    """Generate report for a specific month"""
    print("\n--- Monthly Report ---")
    
    # Get month and year
    month_input = input("Enter month (1-12): ").strip()
    year_input = input("Enter year (YYYY): ").strip()
    
    try:
        month = int(month_input)
        year = int(year_input)
        
        if month < 1 or month > 12:
            print("Invalid month. Please enter 1-12.")
            return
    except ValueError:
        print("Invalid input. Please enter numbers.")
        return
    
    # Filter transactions for this month
    month_str = f"{year}-{month:02d}"
    filtered = [t for t in transactions if t['date'].startswith(month_str)]
    
    if not filtered:
        print(f"\nNo transactions found for {month}/{year}")
        return
    
    # Calculate totals
    income = sum(t['amount'] for t in filtered if t['type'] == 'income')
    expenses = sum(t['amount'] for t in filtered if t['type'] == 'expense')
    balance = income - expenses
    
    print(f"\n=== {month}/{year} Report ===")
    print(f"Transactions: {len(filtered)}")
    print(f"Income:       ${income:,.2f}")
    print(f"Expenses:     ${expenses:,.2f}")
    print(f"Balance:      ${balance:,.2f}")


def display_menu():
    """Display the main menu"""
    print("\n" + "="*40)
    print("     PERSONAL FINANCE TRACKER")
    print("="*40)
    print("1. Add Transaction")
    print("2. View Summary")
    print("3. View by Category")
    print("4. Monthly Report")
    print("5. Exit")
    print("="*40)


def main():
    """Main program loop"""
    print("\n💰 Welcome to Personal Finance Tracker!")
    transactions = load_transactions()
    
    while True:
        display_menu()
        choice = input("\nChoose option (1-5): ").strip()
        
        if choice == '1':
            add_transaction(transactions)
        elif choice == '2':
            view_summary(transactions)
        elif choice == '3':
            view_by_category(transactions)
        elif choice == '4':
            monthly_report(transactions)
        elif choice == '5':
            save_transactions(transactions)
            print("\n✓ Data saved. Goodbye! 👋")
            break
        else:
            print("\n❌ Invalid option. Please choose 1-5.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()