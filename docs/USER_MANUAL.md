# User Manual - Frugal Expense Tracker

## Table of Contents
1. [Getting Started](#getting-started)
2. [User Account Management](#user-account-management)
3. [Managing Expenses](#managing-expenses)
4. [Budget Management](#budget-management)
5. [Reports and Analytics](#reports-and-analytics)
6. [Tips and Best Practices](#tips-and-best-practices)
7. [Troubleshooting](#troubleshooting)

## Getting Started

### Installation

1. **Install Python 3.11 or higher**
   - Download from [python.org](https://python.org)
   - Verify installation: `python --version`

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python src/main.py
   ```

### First Time Setup

1. Launch the application
2. Select "Register" from the menu
3. Provide username, email, and password
4. Login with your credentials

## User Account Management

### Registration

**Requirements:**
- Valid email address
- Password must be at least 8 characters
- Password must contain at least 1 uppercase letter
- Password must contain at least 1 number

**Steps:**
1. Select "Register" from authentication menu
2. Enter username (e.g., "John Doe")
3. Enter email (e.g., "john@example.com")
4. Enter password (e.g., "Password123")
5. Confirm password
6. Registration successful!

### Login

**Steps:**
1. Select "Login" from authentication menu
2. Enter email
3. Enter password
4. Access granted to main menu

### Logout

**Steps:**
1. Select "Logout" from main menu
2. Returned to authentication menu

## Managing Expenses

### Adding an Expense

**Steps:**
1. Select "Add Expense" from main menu
2. Enter amount (e.g., 50.00)
3. Select category:
   - Food
   - Transport
   - Entertainment
   - Bills
   - Shopping
   - Other
4. Enter description (e.g., "Lunch at restaurant")
5. Enter date (YYYY-MM-DD format, or press Enter for today)
6. Expense added successfully!

**Example:**
```
Amount: $50.00
Category: Food
Description: Lunch at Italian restaurant
Date: 2026-01-04
```

### Viewing Expenses

**Steps:**
1. Select "View Expenses" from main menu
2. See list of all expenses with:
   - ID
   - Date
   - Category
   - Amount
   - Description
3. Total spending displayed at bottom

### Editing an Expense

**Steps:**
1. View expenses to find the ID
2. Select "Edit Expense" from main menu
3. Enter expense ID
4. Enter new values (or press Enter to keep current)
5. Expense updated!

### Deleting an Expense

**Steps:**
1. View expenses to find the ID
2. Select "Delete Expense" from main menu
3. Enter expense ID
4. Confirm deletion by typing "yes"
5. Expense removed!

## Budget Management

### Setting a Budget

**Steps:**
1. Select "Set Budget" from main menu
2. Enter category name (e.g., "Food")
3. Enter budget amount (e.g., 500.00)
4. Budget set for current month

**Example:**
```
Category: Food
Budget Amount: $500.00
Month: 2026-01
```

### Viewing Budget Status

**Steps:**
1. Select "View Budget Status" from main menu
2. See table with:
   - Category
   - Budget amount
   - Amount spent
   - Remaining amount
   - Percentage used
   - Status indicator

**Status Indicators:**
- ✓ (Green): Under 80% used
- ⚠ (Yellow): 80-100% used
- ✗ (Red): Over 100% (exceeded)

### Budget Alerts

**Automatic Alerts:**
- When adding an expense that brings you to 80% of budget
- When adding an expense that exceeds 100% of budget

**Example Alert:**
```
⚠️ BUDGET ALERT: You have used 85.0% of your Food budget.
```

## Reports and Analytics

### Monthly Report

**Steps:**
1. Select "Generate Monthly Report" from main menu
2. Enter month (YYYY-MM format, or press Enter for current)
3. View report showing:
   - Total spending
   - Spending by category
   - Percentage breakdown

**Example Output:**
```
=== Report for 2026-01 ===
Total Spending: $750.00

Category Breakdown:
  Food           : $  350.00 ( 46.7%)
  Transport      : $  100.00 ( 13.3%)
  Entertainment  : $  300.00 ( 40.0%)
```

### Spending Trends

**Steps:**
1. Select "View Spending Trends" from main menu
2. Enter number of months to analyze (3, 6, or 12)
3. View spending for each month

**Example:**
```
Spending trends for the last 6 months:
2025-08: $650.00
2025-09: $720.00
2025-10: $680.00
2025-11: $750.00
2025-12: $800.00
2026-01: $750.00
```

### Exporting Data

**CSV Export:**
1. Select "Export Data" from main menu
2. Choose "1" for CSV format
3. File saved to exports/ directory
4. Contains all expenses with date, category, amount, description

**PDF Export:**
1. Select "Export Data" from main menu
2. Choose "2" for PDF format
3. File saved to exports/ directory
4. Contains formatted monthly report

## Tips and Best Practices

### Effective Expense Tracking

1. **Record expenses immediately** - Don't wait until end of day
2. **Be consistent with categories** - Always use same category for similar expenses
3. **Add detailed descriptions** - "Groceries" is better than just "Food"
4. **Review weekly** - Check your spending patterns regularly

### Budget Management

1. **Set realistic budgets** - Based on past spending patterns
2. **Start with major categories** - Food, Transport, Entertainment
3. **Adjust monthly** - Increase/decrease based on needs
4. **Leave buffer** - Set budgets slightly lower than income allows

### Data Organization

1. **Regular exports** - Backup your data monthly
2. **Clean up mistakes** - Edit or delete incorrect entries promptly
3. **Use date filters** - Review specific time periods
4. **Check totals** - Verify numbers match your bank statements

## Troubleshooting

### Common Issues

#### "Registration failed. Email may already exist."
**Solution:** Email addresses must be unique. Try a different email or use password recovery (if implemented).

#### "Invalid credentials. Please try again."
**Solution:** Check email and password spelling. Passwords are case-sensitive.

#### "Password must be at least 8 characters with 1 uppercase and 1 number."
**Solution:** Create a stronger password. Example: "MyPass123"

#### "Amount must be positive."
**Solution:** Enter a positive number without currency symbol. Example: 50.00 (not -50.00 or $50.00)

#### "Expense not found."
**Solution:** Check the expense ID. View expenses first to find correct ID.

#### Database errors
**Solution:** 
1. Check that data/ directory exists and is writable
2. Ensure no other instance is running
3. Try restarting the application

### Getting Help

1. Check this user manual
2. Review README.md for technical information
3. Check CHANGELOG.md for known issues
4. Open an issue on the project repository

## Keyboard Shortcuts

- **Ctrl+C** - Exit application (emergency)
- **Enter** - Use default value (when applicable)

## Data Location

- **Database:** `data/frugal.db`
- **Exports:** `exports/` directory
- **Backups:** Create manual backups of database file

## Security Tips

1. **Use strong passwords** - Mix of letters, numbers, symbols
2. **Don't share account** - Each user should have own account
3. **Regular backups** - Keep copies of your database
4. **Secure your computer** - Use OS-level security features

## Frequently Asked Questions

**Q: Can I have multiple users?**  
A: Yes, each user registers with unique email and has isolated data.

**Q: Can I edit past expenses?**  
A: Yes, use the Edit Expense feature with the expense ID.

**Q: What date format should I use?**  
A: YYYY-MM-DD (e.g., 2026-01-04)

**Q: Can I set budgets for custom categories?**  
A: Yes, you can set budgets for any category name.

**Q: How do I backup my data?**  
A: Copy the file `data/frugal.db` to a safe location.

**Q: Can I import data from other apps?**  
A: Not currently, but CSV import may be added in future.

---

**Version:** 1.0  
**Last Updated:** January 4, 2026

For technical documentation, see `/docs/` directory.
