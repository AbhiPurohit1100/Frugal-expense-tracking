"""
Expense management module implementing Repository pattern.
"""

from datetime import datetime


class ExpenseManager:
    """Manages expense operations."""
    
    def __init__(self, database, user_id):
        """Initialize ExpenseManager."""
        self.db = database
        self.user_id = user_id
    
    def add_expense(self, amount, category, description, date=None):
        """
        Add a new expense.
        
        Args:
            amount: Expense amount
            category: Expense category
            description: Expense description
            date: Expense date (defaults to today)
        
        Returns:
            int: ID of created expense, or None if failed
        """
        if amount <= 0:
            print("Amount must be positive.")
            return None
        
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            cursor = self.db.execute(
                """INSERT INTO expenses (user_id, amount, category, description, date)
                   VALUES (?, ?, ?, ?, ?)""",
                (self.user_id, amount, category, description, date)
            )
            return cursor.lastrowid
        except Exception as e:
            print(f"Error adding expense: {e}")
            return None
    
    def get_expenses(self, category=None, start_date=None, end_date=None):
        """
        Get expenses with optional filters.
        
        Args:
            category: Filter by category
            start_date: Filter by start date
            end_date: Filter by end date
        
        Returns:
            list: List of expense dictionaries
        """
        query = "SELECT * FROM expenses WHERE user_id = ?"
        params = [self.user_id]
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if start_date:
            query += " AND date >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND date <= ?"
            params.append(end_date)
        
        query += " ORDER BY date DESC, created_at DESC"
        
        rows = self.db.fetchall(query, params)
        return [dict(row) for row in rows]
    
    def get_expense(self, expense_id):
        """Get a specific expense by ID."""
        row = self.db.fetchone(
            "SELECT * FROM expenses WHERE id = ? AND user_id = ?",
            (expense_id, self.user_id)
        )
        
        if row:
            return dict(row)
        return None
    
    def update_expense(self, expense_id, amount=None, category=None, description=None, date=None):
        """
        Update an existing expense.
        
        Args:
            expense_id: ID of expense to update
            amount: New amount
            category: New category
            description: New description
            date: New date
        
        Returns:
            bool: True if successful, False otherwise
        """
        # Get current expense
        expense = self.get_expense(expense_id)
        if not expense:
            return False
        
        # Use current values if new ones not provided
        amount = amount if amount is not None else expense['amount']
        category = category if category is not None else expense['category']
        description = description if description is not None else expense['description']
        date = date if date is not None else expense['date']
        
        try:
            self.db.execute(
                """UPDATE expenses 
                   SET amount = ?, category = ?, description = ?, date = ?
                   WHERE id = ? AND user_id = ?""",
                (amount, category, description, date, expense_id, self.user_id)
            )
            return True
        except Exception as e:
            print(f"Error updating expense: {e}")
            return False
    
    def delete_expense(self, expense_id):
        """Delete an expense."""
        try:
            self.db.execute(
                "DELETE FROM expenses WHERE id = ? AND user_id = ?",
                (expense_id, self.user_id)
            )
            return True
        except Exception as e:
            print(f"Error deleting expense: {e}")
            return False
    
    def get_total_spending(self, category=None, start_date=None, end_date=None):
        """Get total spending amount with optional filters."""
        query = "SELECT SUM(amount) as total FROM expenses WHERE user_id = ?"
        params = [self.user_id]
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if start_date:
            query += " AND date >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND date <= ?"
            params.append(end_date)
        
        row = self.db.fetchone(query, params)
        return row['total'] if row['total'] else 0.0
    
    def get_spending_by_category(self, start_date=None, end_date=None):
        """Get spending grouped by category."""
        query = """
            SELECT category, SUM(amount) as total
            FROM expenses
            WHERE user_id = ?
        """
        params = [self.user_id]
        
        if start_date:
            query += " AND date >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND date <= ?"
            params.append(end_date)
        
        query += " GROUP BY category ORDER BY total DESC"
        
        rows = self.db.fetchall(query, params)
        return {row['category']: row['total'] for row in rows}
