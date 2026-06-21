from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Expense:
    """Expense model for tracking individual transactions"""
    id: Optional[int] = None
    amount: float = 0.0
    description: str = ""
    category: str = ""
    date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    
    def __str__(self):
        return f"€{self.amount:.2f} | {self.description} | {self.category} | {self.date}"


@dataclass
class Category:
    """Category model for expense classification"""
    name: str = ""
    
    def __str__(self):
        return self.name