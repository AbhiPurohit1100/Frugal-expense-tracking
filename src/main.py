"""
Frugal Expense Tracker - Main Application
A comprehensive expense tracking system with budgeting capabilities.
"""

import sys
from database import Database
from user_manager import UserManager
from expense_manager import ExpenseManager
from budget_manager import BudgetManager
from report_generator import ReportGenerator
from datetime import datetime


class FrugalExpenseTracker:
    """Main application class for Frugal Expense Tracker."""
    
    def __init__(self):
        """Initialize the application."""
        self.db = Database()
        self.user_manager = UserManager(self.db)
        self.expense_manager = None
        self.budget_manager = None
        self.report_generator = None
        self.current_user = None
    
    def run(self):
        """Main application loop."""
        print("\n" + "="*60)
        print("   FRUGAL EXPENSE TRACKER - Manage Your Finances Wisely")
        print("="*60 + "\n")
        
        while True:
            if not self.current_user:
                self.show_auth_menu()
            else:
                self.show_main_menu()
    
    def show_auth_menu(self):
        """Display authentication menu."""
        print("\n--- Authentication Menu ---")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "1":
            self.login()
        elif choice == "2":
            self.register()
        elif choice == "3":
            print("\nThank you for using Frugal Expense Tracker!")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")
    
    def show_main_menu(self):
        """Display main application menu."""
        print(f"\n--- Welcome, {self.current_user['username']}! ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Edit Expense")
        print("4. Delete Expense")
        print("5. Set Budget")
        print("6. View Budget Status")
        print("7. Generate Monthly Report")
        print("8. View Spending Trends")
        print("9. Export Data")
        print("10. Logout")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "1":
            self.add_expense()
        elif choice == "2":
            self.view_expenses()
        elif choice == "3":
            self.edit_expense()
        elif choice == "4":
            self.delete_expense()
        elif choice == "5":
            self.set_budget()
        elif choice == "6":
            self.view_budget_status()
        elif choice == "7":
            self.generate_report()
        elif choice == "8":
            self.view_trends()
        elif choice == "9":
            self.export_data()
        elif choice == "10":
            self.logout()
        else:
            print("Invalid choice. Please try again.")
    
    def login(self):
        """Handle user login."""
        print("\n--- Login ---")
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        
        user = self.user_manager.authenticate(email, password)
        if user:
            self.current_user = user
            self.expense_manager = ExpenseManager(self.db, user['id'])
            self.budget_manager = BudgetManager(self.db, user['id'])
            self.report_generator = ReportGenerator(self.db, user['id'])
            print(f"\nWelcome back, {user['username']}!")
        else:
            print("\nInvalid credentials. Please try again.")
    
    def register(self):
        """Handle user registration."""
        print("\n--- Register ---")
        username = input("Username: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        confirm_password = input("Confirm Password: ").strip()
        
        if password != confirm_password:
            print("\nPasswords do not match!")
            return
        
        success = self.user_manager.register(username, email, password)
        if success:
            print("\nRegistration successful! Please login.")
        else:
            print("\nRegistration failed. Email may already exist.")
    
    def add_expense(self):
        """Add a new expense."""
        print("\n--- Add Expense ---")
        
        try:
            amount = float(input("Amount: $").strip())
            category = input("Category (Food/Transport/Entertainment/Bills/Shopping/Other): ").strip()
            description = input("Description: ").strip()
            date_str = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
            
            date = date_str if date_str else datetime.now().strftime("%Y-%m-%d")
            
            expense_id = self.expense_manager.add_expense(amount, category, description, date)
            
            if expense_id:
                print(f"\nExpense added successfully! (ID: {expense_id})")
                
                # Check budget alert
                alert = self.budget_manager.check_budget_alert(category)
                if alert:
                    print(f"\n⚠️  BUDGET ALERT: {alert}")
            else:
                print("\nFailed to add expense.")
        except ValueError:
            print("\nInvalid amount. Please enter a number.")
    
    def view_expenses(self):
        """View all expenses."""
        print("\n--- Your Expenses ---")
        
        expenses = self.expense_manager.get_expenses()
        
        if not expenses:
            print("No expenses found.")
            return
        
        print(f"\n{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':<10} {'Description':<30}")
        print("-" * 80)
        
        total = 0
        for exp in expenses:
            print(f"{exp['id']:<5} {exp['date']:<12} {exp['category']:<15} ${exp['amount']:<9.2f} {exp['description']:<30}")
            total += exp['amount']
        
        print("-" * 80)
        print(f"{'TOTAL:':<42} ${total:.2f}")
    
    def edit_expense(self):
        """Edit an existing expense."""
        print("\n--- Edit Expense ---")
        
        try:
            expense_id = int(input("Enter expense ID to edit: ").strip())
            
            expense = self.expense_manager.get_expense(expense_id)
            if not expense:
                print("Expense not found.")
                return
            
            print(f"\nCurrent: ${expense['amount']} - {expense['category']} - {expense['description']}")
            print("(Press Enter to keep current value)")
            
            amount_str = input(f"New Amount (${expense['amount']}): ").strip()
            category = input(f"New Category ({expense['category']}): ").strip()
            description = input(f"New Description ({expense['description']}): ").strip()
            
            amount = float(amount_str) if amount_str else expense['amount']
            category = category if category else expense['category']
            description = description if description else expense['description']
            
            success = self.expense_manager.update_expense(expense_id, amount, category, description)
            
            if success:
                print("\nExpense updated successfully!")
            else:
                print("\nFailed to update expense.")
        except ValueError:
            print("\nInvalid input.")
    
    def delete_expense(self):
        """Delete an expense."""
        print("\n--- Delete Expense ---")
        
        try:
            expense_id = int(input("Enter expense ID to delete: ").strip())
            
            expense = self.expense_manager.get_expense(expense_id)
            if not expense:
                print("Expense not found.")
                return
            
            confirm = input(f"Delete ${expense['amount']} - {expense['category']}? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                success = self.expense_manager.delete_expense(expense_id)
                if success:
                    print("\nExpense deleted successfully!")
                else:
                    print("\nFailed to delete expense.")
        except ValueError:
            print("\nInvalid input.")
    
    def set_budget(self):
        """Set monthly budget."""
        print("\n--- Set Monthly Budget ---")
        
        try:
            category = input("Category (or 'Overall' for total budget): ").strip()
            amount = float(input("Budget Amount: $").strip())
            
            success = self.budget_manager.set_budget(category, amount)
            
            if success:
                print(f"\nBudget set: ${amount} for {category}")
            else:
                print("\nFailed to set budget.")
        except ValueError:
            print("\nInvalid amount.")
    
    def view_budget_status(self):
        """View budget utilization status."""
        print("\n--- Budget Status ---")
        
        status = self.budget_manager.get_budget_status()
        
        if not status:
            print("No budgets set.")
            return
        
        print(f"\n{'Category':<15} {'Budget':<12} {'Spent':<12} {'Remaining':<12} {'% Used':<10}")
        print("-" * 70)
        
        for item in status:
            remaining = item['budget'] - item['spent']
            percent = (item['spent'] / item['budget'] * 100) if item['budget'] > 0 else 0
            
            status_symbol = "✓" if percent < 80 else ("⚠" if percent < 100 else "✗")
            
            print(f"{item['category']:<15} ${item['budget']:<11.2f} ${item['spent']:<11.2f} "
                  f"${remaining:<11.2f} {percent:<9.1f}% {status_symbol}")
    
    def generate_report(self):
        """Generate monthly spending report."""
        print("\n--- Monthly Report ---")
        
        month = input("Month (YYYY-MM, press Enter for current): ").strip()
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        report = self.report_generator.generate_monthly_report(month)
        
        print(f"\n=== Report for {month} ===")
        print(f"Total Spending: ${report['total']:.2f}")
        print(f"\nCategory Breakdown:")
        
        for category, amount in report['by_category'].items():
            percentage = (amount / report['total'] * 100) if report['total'] > 0 else 0
            print(f"  {category:<15}: ${amount:>8.2f} ({percentage:>5.1f}%)")
    
    def view_trends(self):
        """View spending trends."""
        print("\n--- Spending Trends ---")
        
        months = int(input("Number of months to analyze (3/6/12): ").strip() or "6")
        
        trends = self.report_generator.get_spending_trends(months)
        
        print(f"\nSpending trends for the last {months} months:")
        
        for month, amount in trends.items():
            print(f"{month}: ${amount:.2f}")
    
    def export_data(self):
        """Export expense data."""
        print("\n--- Export Data ---")
        print("1. Export to CSV")
        print("2. Export to PDF")
        
        choice = input("Choose format: ").strip()
        
        if choice == "1":
            filename = self.report_generator.export_to_csv()
            print(f"\nData exported to {filename}")
        elif choice == "2":
            filename = self.report_generator.export_to_pdf()
            print(f"\nReport exported to {filename}")
        else:
            print("Invalid choice.")
    
    def logout(self):
        """Logout current user."""
        print(f"\nGoodbye, {self.current_user['username']}!")
        self.current_user = None
        self.expense_manager = None
        self.budget_manager = None
        self.report_generator = None


if __name__ == "__main__":
    app = FrugalExpenseTracker()
    app.run()
