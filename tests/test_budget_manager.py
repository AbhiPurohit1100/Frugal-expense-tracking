"""
Unit tests for BudgetManager module.
Tests budget operations and alert system.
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
from budget_manager import BudgetManager


class TestBudgetManager(unittest.TestCase):
    """Test cases for BudgetManager class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.db = Database()
        self.user_manager = UserManager(self.db)
        
        # Create test user
        self.db.execute("DELETE FROM users WHERE email = 'budget_test@example.com'")
        self.user_manager.register("Budget Test", "budget_test@example.com", "Password123")
        user = self.user_manager.authenticate("budget_test@example.com", "Password123")
        self.user_id = user['id']
        
        self.budget_manager = BudgetManager(self.db, self.user_id)
        self.expense_manager = ExpenseManager(self.db, self.user_id)
        
        # Clean up test data
        self.db.execute("DELETE FROM budgets WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (self.user_id,))
    
    def tearDown(self):
        """Clean up after tests."""
        self.db.execute("DELETE FROM budgets WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM users WHERE email = 'budget_test@example.com'")
    
    def test_set_budget(self):
        """Test setting a budget."""
        result = self.budget_manager.set_budget("Food", 500.00)
        self.assertTrue(result)
    
    def test_set_budget_negative_amount(self):
        """Test that negative budget amounts are rejected."""
        result = self.budget_manager.set_budget("Food", -100.00)
        self.assertFalse(result)
    
    def test_set_budget_zero_amount(self):
        """Test that zero budget amounts are rejected."""
        result = self.budget_manager.set_budget("Food", 0.00)
        self.assertFalse(result)
    
    def test_get_budget(self):
        """Test retrieving a budget."""
        month = datetime.now().strftime("%Y-%m")
        self.budget_manager.set_budget("Food", 500.00, month)
        
        budget = self.budget_manager.get_budget("Food", month)
        self.assertIsNotNone(budget)
        self.assertEqual(budget['amount'], 500.00)
    
    def test_get_nonexistent_budget(self):
        """Test retrieving non-existent budget."""
        budget = self.budget_manager.get_budget("NonExistent", "2026-01")
        self.assertIsNone(budget)
    
    def test_update_budget(self):
        """Test updating existing budget (INSERT OR REPLACE)."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.budget_manager.set_budget("Food", 600.00, month)
        
        budget = self.budget_manager.get_budget("Food", month)
        self.assertEqual(budget['amount'], 600.00)
    
    def test_get_all_budgets(self):
        """Test retrieving all budgets for a month."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.budget_manager.set_budget("Transport", 200.00, month)
        self.budget_manager.set_budget("Entertainment", 300.00, month)
        
        budgets = self.budget_manager.get_all_budgets(month)
        self.assertEqual(len(budgets), 3)
    
    def test_get_budget_status(self):
        """Test budget status calculation."""
        month = datetime.now().strftime("%Y-%m")
        
        # Set budget
        self.budget_manager.set_budget("Food", 500.00, month)
        
        # Add expenses
        self.expense_manager.add_expense(200.00, "Food", "Groceries", f"{month}-05")
        self.expense_manager.add_expense(150.00, "Food", "Restaurant", f"{month}-10")
        
        status = self.budget_manager.get_budget_status(month)
        
        self.assertEqual(len(status), 1)
        self.assertEqual(status[0]['budget'], 500.00)
        self.assertEqual(status[0]['spent'], 350.00)
        self.assertEqual(status[0]['remaining'], 150.00)
        self.assertEqual(status[0]['percentage'], 70.0)
    
    def test_budget_alert_under_threshold(self):
        """Test no alert when spending is under 80%."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.expense_manager.add_expense(300.00, "Food", "Under threshold", f"{month}-05")
        
        alert = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNone(alert)
    
    def test_budget_alert_at_80_percent(self):
        """Test alert when spending reaches 80%."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.expense_manager.add_expense(400.00, "Food", "At 80%", f"{month}-05")
        
        alert = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNotNone(alert)
        self.assertIn("80", alert)
    
    def test_budget_alert_exceeded(self):
        """Test alert when budget is exceeded."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.expense_manager.add_expense(600.00, "Food", "Exceeded", f"{month}-05")
        
        alert = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNotNone(alert)
        self.assertIn("exceeded", alert.lower())
    
    def test_budget_alert_no_budget_set(self):
        """Test no alert when no budget is set."""
        month = datetime.now().strftime("%Y-%m")
        
        self.expense_manager.add_expense(1000.00, "Food", "No budget", f"{month}-05")
        
        alert = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNone(alert)
    
    def test_delete_budget(self):
        """Test deleting a budget."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        result = self.budget_manager.delete_budget("Food", month)
        self.assertTrue(result)
        
        budget = self.budget_manager.get_budget("Food", month)
        self.assertIsNone(budget)
    
    def test_multiple_categories_budget(self):
        """Test managing budgets for multiple categories."""
        month = datetime.now().strftime("%Y-%m")
        
        self.budget_manager.set_budget("Food", 500.00, month)
        self.budget_manager.set_budget("Transport", 200.00, month)
        self.budget_manager.set_budget("Entertainment", 300.00, month)
        
        # Add expenses to different categories
        self.expense_manager.add_expense(250.00, "Food", "Groceries", f"{month}-05")
        self.expense_manager.add_expense(180.00, "Transport", "Gas", f"{month}-10")
        self.expense_manager.add_expense(350.00, "Entertainment", "Concert", f"{month}-15")
        
        status = self.budget_manager.get_budget_status(month)
        
        # Sort by category for consistent testing
        status.sort(key=lambda x: x['category'])
        
        self.assertEqual(len(status), 3)
        
        # Check Entertainment (exceeded)
        ent_status = next(s for s in status if s['category'] == 'Entertainment')
        self.assertGreater(ent_status['percentage'], 100)
        
        # Check Transport (under 100%)
        trans_status = next(s for s in status if s['category'] == 'Transport')
        self.assertLess(trans_status['percentage'], 100)


if __name__ == '__main__':
    unittest.main()
