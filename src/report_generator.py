"""
Report generation module with export capabilities (Strategy pattern).
"""

import csv
from datetime import datetime, timedelta
from pathlib import Path


class ReportGenerator:
    """Generates financial reports and exports data."""
    
    def __init__(self, database, user_id):
        """Initialize ReportGenerator."""
        self.db = database
        self.user_id = user_id
    
    def generate_monthly_report(self, month=None):
        """
        Generate monthly spending report.
        
        Args:
            month: Month in YYYY-MM format (defaults to current)
        
        Returns:
            dict: Report data with total and breakdown by category
        """
        if not month:
            month = datetime.now().strftime("%Y-%m")
        
        start_date = f"{month}-01"
        
        # Calculate end date
        year, mon = map(int, month.split('-'))
        if mon == 12:
            end_date = f"{year + 1}-01-01"
        else:
            end_date = f"{year}-{mon + 1:02d}-01"
        
        # Get total spending
        total_query = """
            SELECT SUM(amount) as total
            FROM expenses
            WHERE user_id = ? AND date >= ? AND date < ?
        """
        total_row = self.db.fetchone(total_query, (self.user_id, start_date, end_date))
        total = total_row['total'] if total_row['total'] else 0.0
        
        # Get spending by category
        category_query = """
            SELECT category, SUM(amount) as amount
            FROM expenses
            WHERE user_id = ? AND date >= ? AND date < ?
            GROUP BY category
            ORDER BY amount DESC
        """
        category_rows = self.db.fetchall(category_query, (self.user_id, start_date, end_date))
        by_category = {row['category']: row['amount'] for row in category_rows}
        
        return {
            'month': month,
            'total': total,
            'by_category': by_category
        }
    
    def get_spending_trends(self, num_months=6):
        """
        Get spending trends over multiple months.
        
        Args:
            num_months: Number of months to analyze
        
        Returns:
            dict: Monthly spending amounts
        """
        trends = {}
        current = datetime.now()
        
        for i in range(num_months):
            # Calculate month
            target_date = current - timedelta(days=30 * i)
            month = target_date.strftime("%Y-%m")
            
            # Get spending for that month
            report = self.generate_monthly_report(month)
            trends[month] = report['total']
        
        return dict(sorted(trends.items()))
    
    def get_category_analysis(self, start_date=None, end_date=None):
        """
        Analyze spending by category.
        
        Args:
            start_date: Start date for analysis
            end_date: End date for analysis
        
        Returns:
            dict: Category analysis with amounts and percentages
        """
        query = """
            SELECT category, SUM(amount) as amount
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
        
        query += " GROUP BY category ORDER BY amount DESC"
        
        rows = self.db.fetchall(query, params)
        
        total = sum(row['amount'] for row in rows)
        
        analysis = {}
        for row in rows:
            percentage = (row['amount'] / total * 100) if total > 0 else 0
            analysis[row['category']] = {
                'amount': row['amount'],
                'percentage': percentage
            }
        
        return analysis
    
    def export_to_csv(self, filename=None):
        """
        Export expense data to CSV file.
        
        Args:
            filename: Output filename (auto-generated if not provided)
        
        Returns:
            str: Path to exported file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expenses_{timestamp}.csv"
        
        export_path = Path(__file__).parent.parent / "exports"
        export_path.mkdir(exist_ok=True)
        
        filepath = export_path / filename
        
        # Get all expenses
        expenses = self.db.fetchall(
            "SELECT date, category, amount, description FROM expenses WHERE user_id = ? ORDER BY date DESC",
            (self.user_id,)
        )
        
        # Write CSV
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Category', 'Amount', 'Description'])
            
            for exp in expenses:
                writer.writerow([exp['date'], exp['category'], exp['amount'], exp['description']])
        
        return str(filepath)
    
    def export_to_pdf(self, filename=None):
        """
        Export monthly report to PDF format (simplified text version).
        
        Args:
            filename: Output filename (auto-generated if not provided)
        
        Returns:
            str: Path to exported file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.txt"
        
        export_path = Path(__file__).parent.parent / "exports"
        export_path.mkdir(exist_ok=True)
        
        filepath = export_path / filename
        
        # Generate report
        month = datetime.now().strftime("%Y-%m")
        report = self.generate_monthly_report(month)
        
        # Write report (simplified text format)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write(f"   FRUGAL EXPENSE TRACKER - Monthly Report\n")
            f.write(f"   Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            
            f.write(f"Report Period: {report['month']}\n")
            f.write(f"Total Spending: ${report['total']:.2f}\n\n")
            
            f.write("Category Breakdown:\n")
            f.write("-"*60 + "\n")
            
            for category, amount in report['by_category'].items():
                percentage = (amount / report['total'] * 100) if report['total'] > 0 else 0
                f.write(f"{category:<20}: ${amount:>10.2f}  ({percentage:>5.1f}%)\n")
            
            f.write("-"*60 + "\n")
            f.write(f"{'TOTAL':<20}: ${report['total']:>10.2f}\n")
            f.write("="*60 + "\n")
        
        return str(filepath)
    
    def get_yearly_summary(self, year=None):
        """Get yearly spending summary."""
        if not year:
            year = datetime.now().year
        
        start_date = f"{year}-01-01"
        end_date = f"{year + 1}-01-01"
        
        query = """
            SELECT SUM(amount) as total
            FROM expenses
            WHERE user_id = ? AND date >= ? AND date < ?
        """
        
        row = self.db.fetchone(query, (self.user_id, start_date, end_date))
        total = row['total'] if row['total'] else 0.0
        
        return {
            'year': year,
            'total': total
        }
