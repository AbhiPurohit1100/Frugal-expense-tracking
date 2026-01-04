# Frugal Expense Tracker - Software Engineering Project

## Project Overview
A comprehensive expense tracking and budgeting application designed to help users manage their finances frugally and efficiently. This project demonstrates best practices in software engineering including requirements analysis, design patterns, testing strategies, and agile development methodologies.

## Team Information
- **Project Name:** Frugal Expense Tracker
- **Domain:** Personal Finance Management
- **Development Date:** January 2026

## Features
- ✅ User registration and authentication
- ✅ Expense tracking with categories
- ✅ Budget planning and monitoring
- ✅ Financial reports and analytics
- ✅ Receipt scanning and storage
- ✅ Multi-currency support
- ✅ Spending alerts and notifications
- ✅ Data export (CSV, PDF)

## Technology Stack
- **Backend:** Python 3.11+
- **Database:** SQLite (development), PostgreSQL (production)
- **Testing:** pytest, unittest
- **Documentation:** Markdown, PlantUML
- **Version Control:** Git

## Project Structure
```
Frugal Testing/
├── src/                    # Source code
├── tests/                  # Test cases
├── docs/                   # Documentation
├── requirements/           # Requirements specifications
├── design/                 # Design documents and diagrams
└── config/                 # Configuration files
```

## Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python src/main.py

# Run tests
pytest tests/
```

## Software Engineering Artifacts

### 1. Requirements
- Functional Requirements (docs/requirements/functional_requirements.md)
- Non-Functional Requirements (docs/requirements/non_functional_requirements.md)
- User Stories (docs/requirements/user_stories.md)

### 2. Design
- System Architecture (design/architecture.md)
- UML Diagrams (design/uml/)
- Database Schema (design/database_schema.md)
- Design Patterns Used (design/design_patterns.md)

### 3. Testing
- Test Plan (docs/testing/test_plan.md)
- Test Cases (tests/)
- Test Coverage Reports

### 4. Documentation
- API Documentation
- User Manual
- Developer Guide

## Key Design Patterns Implemented
1. **Singleton Pattern** - Database connection management
2. **Factory Pattern** - Transaction type creation
3. **Observer Pattern** - Budget alert notifications
4. **Strategy Pattern** - Different export formats
5. **Repository Pattern** - Data access layer

## Testing Strategy
- **Unit Testing:** 85%+ code coverage
- **Integration Testing:** API and database integration
- **System Testing:** End-to-end workflows
- **User Acceptance Testing:** Real-world scenarios

## Quality Assurance
- Code reviews and pull requests
- Continuous integration
- Static code analysis
- Security vulnerability scanning

## Future Enhancements
- Mobile application (iOS/Android)
- AI-powered spending insights
- Investment tracking
- Bill payment reminders
- Social spending comparison

## License
MIT License

## Contact
For questions or feedback, please refer to the documentation or submit an issue.

---
*This project was developed as part of Software Engineering coursework, demonstrating comprehensive understanding of SDLC, design principles, and software testing methodologies.*
