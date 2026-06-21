from typing import List
from database import Database
from models import Expense
from utils import (
    format_currency,
    calculate_total,
    calculate_category_totals,
    validate_amount,
    get_current_date,
    display_expenses
)


class ExpenseTracker:
    """Main expense tracker class with CRUD operations"""
    
    VALID_CATEGORIES = [
        "Food", "Transport", "Entertainment", "Shopping", 
        "Bills", "Health", "Education", "Other"
    ]
    
    def __init__(self):
        self.db = Database()
    
    def add_expense(self):
        """Add a new expense with user input"""
        print("\n💰 Add New Expense")
        print("-" * 40)
        
        # Get amount
        while True:
            amount_input = input("Enter amount (€): ").strip()
            is_valid, amount = validate_amount(amount_input)
            
            if is_valid:
                break
            print("❌ Invalid amount. Please enter a positive number.")
        
        # Get description
        description = input("Enter description: ").strip()
        
        if not description:
            print("❌ Description cannot be empty.")
            return
        
        # Display available categories
        print("\nAvailable categories:")
        for idx, category in enumerate(self.VALID_CATEGORIES, 1):
            print(f"  {idx}. {category}")
        
        # Get category
        while True:
            category_input = input("\nSelect category (number or name): ").strip()
            
            # Check numeric input
            if category_input.isdigit():
                idx = int(category_input)
                if 1 <= idx <= len(self.VALID_CATEGORIES):
                    category = self.VALID_CATEGORIES[idx - 1]
                    break
            # Check text input
            elif category_input.capitalize() in self.VALID_CATEGORIES:
                category = category_input.capitalize()
                break
            
            print("❌ Invalid category. Please try again.")
        
        # Get date (optional)
        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        date = date_input if date_input else get_current_date()
        
        # Create Expense object
        expense = Expense(
            amount=amount,
            description=description,
            category=category,
            date=date
        )
        
        # Save to database
        expense_id = self.db.add_expense(expense)
        expense.id = expense_id
        
        print(f"\n✅ Expense added successfully!")
        print(f"   ID: {expense.id}")
        print(f"   Amount: {format_currency(expense.amount)}")
        print(f"   Description: {expense.description}")
        print(f"   Category: {expense.category}")
        print(f"   Date: {expense.date}")
    
    def delete_expense(self):
        """Delete an expense by ID"""
        print("\n🗑️ Delete Expense")
        print("-" * 40)
        
        # Display all expenses
        expenses = self.db.get_all_expenses()
        
        if not expenses:
            print("📭 No expenses to delete.")
            return
        
        display_expenses(expenses)
        
        # Get expense ID to delete
        while True:
            try:
                expense_id = int(input("Enter expense ID to delete: ").strip())
                break
            except ValueError:
                print("❌ Please enter a valid number.")
        
        # Delete expense
        if self.db.delete_expense(expense_id):
            print(f"\n✅ Expense with ID {expense_id} deleted successfully.")
        else:
            print(f"\n❌ Expense with ID {expense_id} not found.")
    
    def view_all_expenses(self):
        """View all recorded expenses"""
        print("\n📊 All Expenses")
        print("-" * 40)
        
        expenses = self.db.get_all_expenses()
        display_expenses(expenses)
    
    def view_by_category(self):
        """View expenses filtered by category"""
        print("\n📂 View Expenses by Category")
        print("-" * 40)
        
        # Display available categories
        print("Available categories:")
        for idx, category in enumerate(self.VALID_CATEGORIES, 1):
            print(f"  {idx}. {category}")
        
        # Get category selection
        while True:
            category_input = input("\nSelect category (number or name): ").strip()
            
            if category_input.isdigit():
                idx = int(category_input)
                if 1 <= idx <= len(self.VALID_CATEGORIES):
                    category = self.VALID_CATEGORIES[idx - 1]
                    break
            elif category_input.capitalize() in self.VALID_CATEGORIES:
                category = category_input.capitalize()
                break
            
            print("❌ Invalid category. Please try again.")
        
        # Retrieve and display expenses
        expenses = self.db.get_expenses_by_category(category)
        
        print(f"\n📂 Expenses in '{category}' category:")
        display_expenses(expenses)
    
    def generate_report(self):
        """Generate a comprehensive expense report"""
        print("\n📈 Expense Report")
        print("=" * 50)
        
        expenses = self.db.get_all_expenses()
        
        if not expenses:
            print("📭 No expenses recorded yet.")
            return
        
        # Overall statistics
        total = calculate_total(expenses)
        count = len(expenses)
        average = total / count if count > 0 else 0
        
        print(f"\n📊 Summary:")
        print(f"   Total Expenses: {format_currency(total)}")
        print(f"   Number of Transactions: {count}")
        print(f"   Average Expense: {format_currency(average)}")
        
        # Category breakdown
        category_totals = calculate_category_totals(expenses)
        
        print(f"\n📂 Breakdown by Category:")
        print("-" * 50)
        
        sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
        
        for category, amount in sorted_categories:
            percentage = (amount / total) * 100 if total > 0 else 0
            print(f"   {category:<20} {format_currency(amount):<12} ({percentage:.1f}%)")
        
        print("=" * 50)
    
    def close(self):
        """Close the database connection"""
        self.db.close()