"""
Unit tests for ExpenseManager module.
Tests expense CRUD operations and filtering.
"""

import unittest
import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from database import Database
from user_manager import UserManager
from expense_manager import ExpenseManager


class TestExpenseManager(unittest.TestCase):
    """Test cases for ExpenseManager class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.db = Database()
        self.user_manager = UserManager(self.db)
        
        # Create test user
        self.db.execute("DELETE FROM users WHERE email = 'expense_test@example.com'")
        self.user_manager.register("Expense Test", "expense_test@example.com", "Password123")
        user = self.user_manager.authenticate("expense_test@example.com", "Password123")
        self.user_id = user['id']
        
        self.expense_manager = ExpenseManager(self.db, self.user_id)
        
        # Clean up test expenses
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (self.user_id,))
    
    def tearDown(self):
        """Clean up after tests."""
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM users WHERE email = 'expense_test@example.com'")
    
    def test_add_expense(self):
        """Test adding a new expense."""
        expense_id = self.expense_manager.add_expense(
            amount=50.00,
            category="Food",
            description="Lunch at restaurant"
        )
        self.assertIsNotNone(expense_id)
        self.assertGreater(expense_id, 0)
    
    def test_add_expense_with_date(self):
        """Test adding expense with specific date."""
        date = "2026-01-01"
        expense_id = self.expense_manager.add_expense(
            amount=100.00,
            category="Entertainment",
            description="Concert tickets",
            date=date
        )
        
        expense = self.expense_manager.get_expense(expense_id)
        self.assertEqual(expense['date'], date)
    
    def test_add_expense_negative_amount(self):
        """Test that negative amounts are rejected."""
        expense_id = self.expense_manager.add_expense(
            amount=-50.00,
            category="Food",
            description="Invalid expense"
        )
        self.assertIsNone(expense_id)
    
    def test_get_expenses(self):
        """Test retrieving all expenses."""
        # Add multiple expenses
        self.expense_manager.add_expense(50.00, "Food", "Lunch")
        self.expense_manager.add_expense(30.00, "Transport", "Bus fare")
        self.expense_manager.add_expense(100.00, "Entertainment", "Movie")
        
        expenses = self.expense_manager.get_expenses()
        self.assertEqual(len(expenses), 3)
    
    def test_get_expense_by_id(self):
        """Test retrieving specific expense by ID."""
        expense_id = self.expense_manager.add_expense(75.00, "Shopping", "Groceries")
        
        expense = self.expense_manager.get_expense(expense_id)
        self.assertIsNotNone(expense)
        self.assertEqual(expense['amount'], 75.00)
        self.assertEqual(expense['category'], "Shopping")
    
    def test_get_nonexistent_expense(self):
        """Test retrieving non-existent expense."""
        expense = self.expense_manager.get_expense(99999)
        self.assertIsNone(expense)
    
    def test_update_expense(self):
        """Test updating an expense."""
        expense_id = self.expense_manager.add_expense(50.00, "Food", "Original")
        
        result = self.expense_manager.update_expense(
            expense_id,
            amount=60.00,
            description="Updated"
        )
        self.assertTrue(result)
        
        expense = self.expense_manager.get_expense(expense_id)
        self.assertEqual(expense['amount'], 60.00)
        self.assertEqual(expense['description'], "Updated")
    
    def test_update_nonexistent_expense(self):
        """Test updating non-existent expense fails."""
        result = self.expense_manager.update_expense(99999, amount=100.00)
        self.assertFalse(result)
    
    def test_delete_expense(self):
        """Test deleting an expense."""
        expense_id = self.expense_manager.add_expense(50.00, "Food", "To delete")
        
        result = self.expense_manager.delete_expense(expense_id)
        self.assertTrue(result)
        
        expense = self.expense_manager.get_expense(expense_id)
        self.assertIsNone(expense)
    
    def test_delete_nonexistent_expense(self):
        """Test deleting non-existent expense."""
        result = self.expense_manager.delete_expense(99999)
        self.assertTrue(result)  # Should not raise error
    
    def test_filter_by_category(self):
        """Test filtering expenses by category."""
        self.expense_manager.add_expense(50.00, "Food", "Lunch")
        self.expense_manager.add_expense(30.00, "Food", "Dinner")
        self.expense_manager.add_expense(100.00, "Transport", "Gas")
        
        food_expenses = self.expense_manager.get_expenses(category="Food")
        self.assertEqual(len(food_expenses), 2)
        
        for expense in food_expenses:
            self.assertEqual(expense['category'], "Food")
    
    def test_filter_by_date_range(self):
        """Test filtering expenses by date range."""
        self.expense_manager.add_expense(50.00, "Food", "Day 1", "2026-01-01")
        self.expense_manager.add_expense(30.00, "Food", "Day 5", "2026-01-05")
        self.expense_manager.add_expense(100.00, "Food", "Day 10", "2026-01-10")
        
        expenses = self.expense_manager.get_expenses(
            start_date="2026-01-03",
            end_date="2026-01-08"
        )
        
        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0]['description'], "Day 5")
    
    def test_get_total_spending(self):
        """Test calculating total spending."""
        self.expense_manager.add_expense(50.00, "Food", "Lunch")
        self.expense_manager.add_expense(30.00, "Transport", "Bus")
        self.expense_manager.add_expense(100.00, "Entertainment", "Movie")
        
        total = self.expense_manager.get_total_spending()
        self.assertEqual(total, 180.00)
    
    def test_get_total_spending_by_category(self):
        """Test calculating total spending for specific category."""
        self.expense_manager.add_expense(50.00, "Food", "Lunch")
        self.expense_manager.add_expense(30.00, "Food", "Dinner")
        self.expense_manager.add_expense(100.00, "Transport", "Gas")
        
        food_total = self.expense_manager.get_total_spending(category="Food")
        self.assertEqual(food_total, 80.00)
    
    def test_get_spending_by_category(self):
        """Test getting spending breakdown by category."""
        self.expense_manager.add_expense(50.00, "Food", "Lunch")
        self.expense_manager.add_expense(30.00, "Food", "Dinner")
        self.expense_manager.add_expense(100.00, "Transport", "Gas")
        self.expense_manager.add_expense(200.00, "Entertainment", "Concert")
        
        breakdown = self.expense_manager.get_spending_by_category()
        
        self.assertEqual(breakdown['Food'], 80.00)
        self.assertEqual(breakdown['Transport'], 100.00)
        self.assertEqual(breakdown['Entertainment'], 200.00)
    
    def test_expense_ordering(self):
        """Test that expenses are ordered by date (descending)."""
        self.expense_manager.add_expense(50.00, "Food", "Oldest", "2026-01-01")
        self.expense_manager.add_expense(30.00, "Food", "Middle", "2026-01-05")
        self.expense_manager.add_expense(100.00, "Food", "Newest", "2026-01-10")
        
        expenses = self.expense_manager.get_expenses()
        
        self.assertEqual(expenses[0]['description'], "Newest")
        self.assertEqual(expenses[1]['description'], "Middle")
        self.assertEqual(expenses[2]['description'], "Oldest")


if __name__ == '__main__':
    unittest.main()
