from datetime import datetime
from typing import List
from models import Expense


def format_currency(amount: float) -> str:
    """Format amount as Euro currency"""
    return f"€{amount:.2f}"


def calculate_total(expenses: List[Expense]) -> float:
    """Calculate the total sum of all expenses"""
    return sum(expense.amount for expense in expenses)


def calculate_category_totals(expenses: List[Expense]) -> dict:
    """Calculate total expenses grouped by category"""
    category_totals = {}
    
    for expense in expenses:
        if expense.category in category_totals:
            category_totals[expense.category] += expense.amount
        else:
            category_totals[expense.category] = expense.amount
    
    return category_totals


def validate_amount(amount_str: str) -> tuple[bool, float]:
    """Validate and parse the input amount"""
    try:
        amount = float(amount_str)
        if amount <= 0:
            return False, 0.0
        return True, amount
    except ValueError:
        return False, 0.0


def get_current_date() -> str:
    """Get the current date in YYYY-MM-DD format"""
    return datetime.now().strftime("%Y-%m-%d")


def display_expenses(expenses: List[Expense]):
    """Display a formatted list of expenses"""
    if not expenses:
        print("\n📭 No expenses found.")
        return
    
    print("\n" + "="*70)
    print(f"{'ID':<5} {'Amount':<12} {'Category':<15} {'Description':<25} {'Date':<12}")
    print("="*70)
    
    for expense in expenses:
        print(f"{expense.id:<5} {format_currency(expense.amount):<12} {expense.category:<15} {expense.description:<25} {expense.date:<12}")
    
    print("="*70)
    print(f"Total: {format_currency(calculate_total(expenses))}")
    print()