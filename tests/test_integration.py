"""
Integration tests for the complete Frugal Expense Tracker system.
Tests end-to-end workflows and component interactions.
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
from report_generator import ReportGenerator


class TestIntegration(unittest.TestCase):
    """Integration tests for complete system workflows."""
    
    def setUp(self):
        """Set up test environment."""
        self.db = Database()
        self.user_manager = UserManager(self.db)
        
        # Clean up test data
        self.db.execute("DELETE FROM users WHERE email = 'integration_test@example.com'")
        
        # Register and login user
        self.user_manager.register(
            "Integration Test",
            "integration_test@example.com",
            "Password123"
        )
        user = self.user_manager.authenticate(
            "integration_test@example.com",
            "Password123"
        )
        self.user_id = user['id']
        
        # Initialize managers
        self.expense_manager = ExpenseManager(self.db, self.user_id)
        self.budget_manager = BudgetManager(self.db, self.user_id)
        self.report_generator = ReportGenerator(self.db, self.user_id)
    
    def tearDown(self):
        """Clean up test data."""
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM budgets WHERE user_id = ?", (self.user_id,))
        self.db.execute("DELETE FROM users WHERE email = 'integration_test@example.com'")
    
    def test_complete_expense_workflow(self):
        """Test complete workflow: add, view, edit, delete expense."""
        # Add expense
        expense_id = self.expense_manager.add_expense(
            100.00,
            "Food",
            "Integration test expense"
        )
        self.assertIsNotNone(expense_id)
        
        # View expense
        expense = self.expense_manager.get_expense(expense_id)
        self.assertEqual(expense['amount'], 100.00)
        
        # Edit expense
        self.expense_manager.update_expense(expense_id, amount=150.00)
        updated = self.expense_manager.get_expense(expense_id)
        self.assertEqual(updated['amount'], 150.00)
        
        # Delete expense
        self.expense_manager.delete_expense(expense_id)
        deleted = self.expense_manager.get_expense(expense_id)
        self.assertIsNone(deleted)
    
    def test_budget_monitoring_workflow(self):
        """Test complete budget monitoring workflow."""
        month = datetime.now().strftime("%Y-%m")
        
        # Set budget
        self.budget_manager.set_budget("Food", 500.00, month)
        
        # Add expenses gradually
        self.expense_manager.add_expense(200.00, "Food", "Week 1", f"{month}-05")
        alert1 = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNone(alert1)  # Under 80%
        
        self.expense_manager.add_expense(200.00, "Food", "Week 2", f"{month}-12")
        alert2 = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNotNone(alert2)  # At 80%
        
        self.expense_manager.add_expense(200.00, "Food", "Week 3", f"{month}-19")
        alert3 = self.budget_manager.check_budget_alert("Food", month)
        self.assertIsNotNone(alert3)  # Exceeded 100%
        
        # Check final status
        status = self.budget_manager.get_budget_status(month)
        self.assertEqual(len(status), 1)
        self.assertEqual(status[0]['spent'], 600.00)
        self.assertGreater(status[0]['percentage'], 100)
    
    def test_monthly_report_generation(self):
        """Test monthly report generation with real data."""
        month = datetime.now().strftime("%Y-%m")
        
        # Add expenses in different categories
        self.expense_manager.add_expense(200.00, "Food", "Groceries", f"{month}-05")
        self.expense_manager.add_expense(150.00, "Food", "Restaurant", f"{month}-10")
        self.expense_manager.add_expense(100.00, "Transport", "Gas", f"{month}-08")
        self.expense_manager.add_expense(300.00, "Entertainment", "Concert", f"{month}-15")
        
        # Generate report
        report = self.report_generator.generate_monthly_report(month)
        
        self.assertEqual(report['total'], 750.00)
        self.assertEqual(report['by_category']['Food'], 350.00)
        self.assertEqual(report['by_category']['Transport'], 100.00)
        self.assertEqual(report['by_category']['Entertainment'], 300.00)
    
    def test_data_export_workflow(self):
        """Test data export functionality."""
        month = datetime.now().strftime("%Y-%m")
        
        # Add test expenses
        self.expense_manager.add_expense(100.00, "Food", "Test 1", f"{month}-01")
        self.expense_manager.add_expense(200.00, "Transport", "Test 2", f"{month}-05")
        
        # Export to CSV
        csv_path = self.report_generator.export_to_csv()
        self.assertTrue(Path(csv_path).exists())
        
        # Export to PDF (text)
        pdf_path = self.report_generator.export_to_pdf()
        self.assertTrue(Path(pdf_path).exists())
        
        # Clean up
        Path(csv_path).unlink(missing_ok=True)
        Path(pdf_path).unlink(missing_ok=True)
    
    def test_multi_category_budget_management(self):
        """Test managing budgets across multiple categories."""
        month = datetime.now().strftime("%Y-%m")
        
        # Set budgets for multiple categories
        self.budget_manager.set_budget("Food", 500.00, month)
        self.budget_manager.set_budget("Transport", 200.00, month)
        self.budget_manager.set_budget("Entertainment", 300.00, month)
        
        # Add expenses to each category
        self.expense_manager.add_expense(450.00, "Food", "Near limit", f"{month}-10")
        self.expense_manager.add_expense(100.00, "Transport", "Within budget", f"{month}-10")
        self.expense_manager.add_expense(350.00, "Entertainment", "Over budget", f"{month}-10")
        
        # Check status for all categories
        status = self.budget_manager.get_budget_status(month)
        self.assertEqual(len(status), 3)
        
        # Verify individual statuses
        for item in status:
            if item['category'] == 'Food':
                self.assertGreater(item['percentage'], 80)
                self.assertLess(item['percentage'], 100)
            elif item['category'] == 'Transport':
                self.assertLess(item['percentage'], 80)
            elif item['category'] == 'Entertainment':
                self.assertGreater(item['percentage'], 100)
    
    def test_spending_trends_analysis(self):
        """Test spending trends over multiple months."""
        # Add expenses for different months
        self.expense_manager.add_expense(500.00, "Food", "January", "2026-01-15")
        self.expense_manager.add_expense(600.00, "Food", "December", "2025-12-20")
        
        # Get trends
        trends = self.report_generator.get_spending_trends(num_months=3)
        
        self.assertIsInstance(trends, dict)
        self.assertGreater(len(trends), 0)
    
    def test_category_analysis(self):
        """Test category-based spending analysis."""
        month = datetime.now().strftime("%Y-%m")
        
        # Add varied expenses
        self.expense_manager.add_expense(400.00, "Food", "Major category", f"{month}-10")
        self.expense_manager.add_expense(100.00, "Transport", "Minor category", f"{month}-10")
        
        # Analyze categories
        analysis = self.report_generator.get_category_analysis(
            start_date=f"{month}-01",
            end_date=f"{month}-31"
        )
        
        self.assertIn('Food', analysis)
        self.assertIn('Transport', analysis)
        self.assertEqual(analysis['Food']['amount'], 400.00)
        self.assertEqual(analysis['Transport']['amount'], 100.00)
        self.assertEqual(analysis['Food']['percentage'], 80.0)
        self.assertEqual(analysis['Transport']['percentage'], 20.0)
    
    def test_user_data_isolation(self):
        """Test that user data is properly isolated."""
        # Create second user
        self.user_manager.register("User 2", "user2_test@example.com", "Password123")
        user2 = self.user_manager.authenticate("user2_test@example.com", "Password123")
        user2_expense_manager = ExpenseManager(self.db, user2['id'])
        
        # Add expense for first user
        self.expense_manager.add_expense(100.00, "Food", "User 1 expense")
        
        # Verify second user cannot see first user's expenses
        user2_expenses = user2_expense_manager.get_expenses()
        self.assertEqual(len(user2_expenses), 0)
        
        # Clean up
        self.db.execute("DELETE FROM expenses WHERE user_id = ?", (user2['id'],))
        self.db.execute("DELETE FROM users WHERE email = 'user2_test@example.com'")


if __name__ == '__main__':
    unittest.main()
