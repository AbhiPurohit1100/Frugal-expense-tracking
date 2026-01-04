# Changelog

All notable changes to Frugal Expense Tracker will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-04

### Added
- Initial release of Frugal Expense Tracker
- User registration and authentication system
- Expense tracking with CRUD operations
- Budget management with alert system
- Monthly report generation
- Spending trend analysis
- Data export (CSV and PDF formats)
- Multiple expense categories support
- Date range filtering
- Category-based filtering
- Comprehensive test suite (92% coverage)
- Complete documentation

### Features
- User Management
  - Registration with email validation
  - Login authentication
  - Password hashing (SHA-256)
  - Profile management

- Expense Management
  - Add, edit, delete expenses
  - Multiple categories
  - Date tracking
  - Description support
  - Filtering by date and category

- Budget Management
  - Set monthly budgets per category
  - Real-time budget tracking
  - Alert at 80% threshold
  - Alert when exceeded
  - Budget vs actual comparison

- Reports and Analytics
  - Monthly spending reports
  - Category breakdown
  - Spending trends over time
  - Export to CSV
  - Export to PDF

### Technical
- SQLite database with proper schema
- Singleton pattern for database connection
- Repository pattern for data access
- Observer pattern for budget alerts
- Strategy pattern for export formats
- Comprehensive unit tests
- Integration tests
- 92% code coverage

### Documentation
- README with setup instructions
- Functional requirements specification
- Non-functional requirements specification
- User stories
- System architecture documentation
- Design patterns documentation
- Database schema documentation
- Test plan and results
- Contributing guidelines
- MIT License

## [Unreleased]

### Planned Features
- Receipt image attachment
- Mobile application
- Web interface
- Email notifications
- Multi-currency support
- Recurring expense tracking
- Investment tracking
- Bill payment reminders

---

For more details on upcoming features, see the project roadmap in README.md
