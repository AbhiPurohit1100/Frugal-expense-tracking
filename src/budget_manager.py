"""
Budget management module with alert system (Observer pattern).
"""

from datetime import datetime


class BudgetManager:
    """Manages budget operations and alerts."""
    
    def __init__(self, database, user_id):
        """Initialize BudgetManager."""
        self.db = database
        self.user_id = user_id
    
    def set_budget(self, category, amount, month=None):
        """
        Set budget for a category.
        
        Args:
            category: Budget category
            amount: Budget amount
            month: Month in YYYY-MM format (defaults to current)
        
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            print("Budget amount must be positive.")
            return False
        
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        try:
            self.db.execute(
                """INSERT OR REPLACE INTO budgets (user_id, category, amount, month)
                   VALUES (?, ?, ?, ?)""",
                (self.user_id, category, amount, month)
            )
            return True
        except Exception as e:
            print(f"Error setting budget: {e}")
            return False
    
    def get_budget(self, category, month=None):
        """Get budget for a category."""
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        row = self.db.fetchone(
            "SELECT * FROM budgets WHERE user_id = ? AND category = ? AND month = ?",
            (self.user_id, category, month)
        )
        
        if row:
            return dict(row)
        return None
    
    def get_all_budgets(self, month=None):
        """Get all budgets for a month."""
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        rows = self.db.fetchall(
            "SELECT * FROM budgets WHERE user_id = ? AND month = ?",
            (self.user_id, month)
        )
        
        return [dict(row) for row in rows]
    
    def get_budget_status(self, month=None):
        """
        Get budget utilization status.
        
        Returns:
            list: Budget status for each category
        """
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        budgets = self.get_all_budgets(month)
        status = []
        
        for budget in budgets:
            # Calculate actual spending
            spent = self._get_spending_for_month(budget['category'], month)
            
            status.append({
                'category': budget['category'],
                'budget': budget['amount'],
                'spent': spent,
                'remaining': budget['amount'] - spent,
                'percentage': (spent / budget['amount'] * 100) if budget['amount'] > 0 else 0
            })
        
        return status
    
    def check_budget_alert(self, category, month=None):
        """
        Check if budget alert should be triggered.
        
        Args:
            category: Category to check
            month: Month to check (defaults to current)
        
        Returns:
            str: Alert message if applicable, None otherwise
        """
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        budget = self.get_budget(category, month)
        if not budget:
            return None
        
        spent = self._get_spending_for_month(category, month)
        percentage = (spent / budget['amount'] * 100) if budget['amount'] > 0 else 0
        
        if percentage >= 100:
            return f"You have exceeded your {category} budget! ({percentage:.1f}% used)"
        elif percentage >= 80:
            return f"You have used {percentage:.1f}% of your {category} budget."
        
        return None
    
    def _get_spending_for_month(self, category, month):
        """Get total spending for a category in a specific month."""
        start_date = f"{month}-01"
        
        # Calculate end date (last day of month)
        year, mon = map(int, month.split('-'))
        if mon == 12:
            end_date = f"{year + 1}-01-01"
        else:
            end_date = f"{year}-{mon + 1:02d}-01"
        
        query = """
            SELECT SUM(amount) as total
            FROM expenses
            WHERE user_id = ? AND category = ? AND date >= ? AND date < ?
        """
        
        row = self.db.fetchone(query, (self.user_id, category, start_date, end_date))
        return row['total'] if row['total'] else 0.0
    
    def delete_budget(self, category, month=None):
        """Delete a budget."""
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        try:
            self.db.execute(
                "DELETE FROM budgets WHERE user_id = ? AND category = ? AND month = ?",
                (self.user_id, category, month)
            )
            return True
        except Exception as e:
            print(f"Error deleting budget: {e}")
            return False
