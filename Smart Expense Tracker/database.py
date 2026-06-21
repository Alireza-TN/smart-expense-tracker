import sqlite3
from typing import List, Optional
from models import Expense


class Database:
    """SQLite database management class"""
    
    def __init__(self, db_name: str = "expenses.db"):
        self.db_name = db_name
        self.connection = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Establish connection to the database"""
        self.connection = sqlite3.connect(self.db_name)
        self.connection.row_factory = sqlite3.Row
    
    def _create_tables(self):
        """Create necessary database tables if they don't exist"""
        cursor = self.connection.cursor()
        
        # Create expenses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        ''')
        
        self.connection.commit()
    
    def add_expense(self, expense: Expense) -> int:
        """Add a new expense to the database"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO expenses (amount, description, category, date)
            VALUES (?, ?, ?, ?)
        ''', (expense.amount, expense.description, expense.category, expense.date))
        
        self.connection.commit()
        return cursor.lastrowid
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense by its ID"""
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        
        self.connection.commit()
        return cursor.rowcount > 0
    
    def get_all_expenses(self) -> List[Expense]:
        """Retrieve all expenses from the database"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
        
        rows = cursor.fetchall()
        expenses = []
        
        for row in rows:
            expense = Expense(
                id=row['id'],
                amount=row['amount'],
                description=row['description'],
                category=row['category'],
                date=row['date']
            )
            expenses.append(expense)
        
        return expenses
    
    def get_expenses_by_category(self, category: str) -> List[Expense]:
        """Retrieve expenses filtered by category"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM expenses WHERE category = ? ORDER BY date DESC', (category,))
        
        rows = cursor.fetchall()
        expenses = []
        
        for row in rows:
            expense = Expense(
                id=row['id'],
                amount=row['amount'],
                description=row['description'],
                category=row['category'],
                date=row['date']
            )
            expenses.append(expense)
        
        return expenses
    
    def close(self):
        """Close the database connection"""
        if self.connection:
            self.connection.close()