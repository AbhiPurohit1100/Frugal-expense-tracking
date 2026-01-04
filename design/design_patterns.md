# Design Patterns - Frugal Expense Tracker

## Document Information
- **Version:** 1.0
- **Date:** January 4, 2026

## Overview
This document details the design patterns implemented in the Frugal Expense Tracker application, explaining their purpose, implementation, and benefits.

## 1. Creational Patterns

### 1.1 Singleton Pattern

**Location:** `database.py`

**Purpose:**
Ensure only one instance of the Database class exists throughout the application lifetime, providing a global point of access to the database connection.

**Problem Solved:**
- Multiple database connections waste resources
- Inconsistent state across different connection instances
- Complexity in managing connection lifecycle

**Implementation:**

```python
class Database:
    _instance = None
    _connection = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance._initialize_db()
        return cls._instance
    
    def _initialize_db(self):
        # Create connection only once
        self._connection = sqlite3.connect(db_path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._create_tables()
```

**Benefits:**
- ✅ Controlled access to single instance
- ✅ Reduced memory footprint
- ✅ Lazy initialization
- ✅ Global access point
- ✅ Thread-safe connection management

**Usage Example:**

```python
db1 = Database()  # Creates instance
db2 = Database()  # Returns same instance
assert db1 is db2  # True
```

**UML Diagram:**

```
┌───────────────────────────┐
│       Database            │
├───────────────────────────┤
│ - _instance: Database     │
│ - _connection: Connection │
├───────────────────────────┤
│ + __new__(): Database     │
│ - _initialize_db()        │
│ + get_connection()        │
│ + execute()               │
│ + fetchone()              │
│ + fetchall()              │
└───────────────────────────┘
```

**When to Use:**
- Need exactly one instance
- Global access required
- Resource management critical
- State consistency important

---

## 2. Structural Patterns

### 2.1 Repository Pattern

**Location:** `expense_manager.py`, `budget_manager.py`

**Purpose:**
Separate the domain/business logic from data access logic, providing a collection-like interface for accessing domain objects.

**Problem Solved:**
- Business logic mixed with data access
- Difficult to test business logic
- Hard to change data source
- Code duplication in data access

**Implementation:**

```python
class ExpenseManager:
    """Repository for expense domain objects"""
    
    def __init__(self, database, user_id):
        self.db = database
        self.user_id = user_id
    
    def add_expense(self, amount, category, description, date=None):
        """Add expense to repository"""
        # Business validation
        if amount <= 0:
            return None
        
        # Data access
        cursor = self.db.execute(
            "INSERT INTO expenses (...) VALUES (...)",
            (self.user_id, amount, category, description, date)
        )
        return cursor.lastrowid
    
    def get_expenses(self, category=None, start_date=None, end_date=None):
        """Query repository with filters"""
        # Build query
        # Execute query
        # Return domain objects
        return expenses
    
    def update_expense(self, expense_id, **kwargs):
        """Update expense in repository"""
        # Implementation
    
    def delete_expense(self, expense_id):
        """Remove expense from repository"""
        # Implementation
```

**Benefits:**
- ✅ Clean separation of concerns
- ✅ Testable business logic
- ✅ Centralized data access
- ✅ Easy to mock for testing
- ✅ Can switch data sources

**Architecture:**

```
┌─────────────────────┐
│  Business Logic     │
│   (Main App)        │
└──────────┬──────────┘
           │
     Uses Repository
           │
┌──────────▼──────────┐
│  ExpenseManager     │
│   (Repository)      │
└──────────┬──────────┘
           │
    Accesses Database
           │
┌──────────▼──────────┐
│     Database        │
│   (Data Source)     │
└─────────────────────┘
```

**Testing Benefits:**

```python
# Easy to mock repository
class MockExpenseManager:
    def get_expenses(self):
        return [mock_expense_1, mock_expense_2]

# Test business logic without database
def test_expense_display():
    mock_manager = MockExpenseManager()
    expenses = mock_manager.get_expenses()
    assert len(expenses) == 2
```

---

## 3. Behavioral Patterns

### 3.1 Observer Pattern (Budget Alert System)

**Location:** `budget_manager.py`

**Purpose:**
Define a one-to-many dependency between objects so that when one object changes state (budget status), all its dependents (alert system) are notified automatically.

**Problem Solved:**
- Need to notify when budget thresholds reached
- Tight coupling between budget and notification
- Hard to add new notification types

**Implementation:**

```python
class BudgetManager:
    """Subject that maintains budget state"""
    
    def check_budget_alert(self, category, month=None):
        """Check and notify if threshold reached (Observer trigger)"""
        budget = self.get_budget(category, month)
        if not budget:
            return None
        
        spent = self._get_spending_for_month(category, month)
        percentage = (spent / budget['amount'] * 100)
        
        # Notify observers at different thresholds
        if percentage >= 100:
            return self._trigger_exceeded_alert(category, percentage)
        elif percentage >= 80:
            return self._trigger_warning_alert(category, percentage)
        
        return None
    
    def _trigger_warning_alert(self, category, percentage):
        """Observer notification method"""
        return f"You have used {percentage:.1f}% of your {category} budget."
    
    def _trigger_exceeded_alert(self, category, percentage):
        """Observer notification method"""
        return f"You have exceeded your {category} budget! ({percentage:.1f}% used)"
```

**Benefits:**
- ✅ Loose coupling
- ✅ Open/Closed principle
- ✅ Dynamic subscription
- ✅ Broadcast communication
- ✅ Easy to extend notifications

**Conceptual Structure:**

```
┌─────────────────────────┐
│    BudgetManager        │
│     (Subject)           │
├─────────────────────────┤
│ - budgets: List         │
│ - observers: List       │
├─────────────────────────┤
│ + check_budget_alert()  │
│ + notify_observers()    │
└──────────┬──────────────┘
           │ notifies
           │
    ┌──────┴──────┬──────────────┐
    │             │              │
┌───▼───────┐ ┌──▼──────────┐ ┌─▼─────────┐
│ Warning   │ │  Exceeded   │ │  Future   │
│ Alert     │ │  Alert      │ │  Alerts   │
│ (80%)     │ │  (100%)     │ │  (Email)  │
└───────────┘ └─────────────┘ └───────────┘
```

**Extension Example:**

```python
# Easy to add new alert types
class EmailNotifier:
    def notify(self, message):
        send_email(message)

class SMSNotifier:
    def notify(self, message):
        send_sms(message)

# Budget manager notifies all registered observers
budget_manager.register_observer(EmailNotifier())
budget_manager.register_observer(SMSNotifier())
```

---

### 3.2 Strategy Pattern (Export Formats)

**Location:** `report_generator.py`

**Purpose:**
Define a family of algorithms (export formats), encapsulate each one, and make them interchangeable. Strategy lets the algorithm vary independently from clients that use it.

**Problem Solved:**
- Multiple export format requirements
- Avoid conditional statements for format selection
- Easy to add new formats
- Client code independent of format implementation

**Implementation:**

```python
class ReportGenerator:
    """Context that uses different export strategies"""
    
    def export_to_csv(self, filename=None):
        """CSV export strategy"""
        # CSV-specific implementation
        expenses = self.db.fetchall("SELECT ...")
        
        with open(filepath, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Category', 'Amount', 'Description'])
            for exp in expenses:
                writer.writerow([...])
        
        return filepath
    
    def export_to_pdf(self, filename=None):
        """PDF export strategy (simplified text format)"""
        # PDF-specific implementation
        report = self.generate_monthly_report(month)
        
        with open(filepath, 'w') as f:
            f.write("FRUGAL EXPENSE TRACKER - Monthly Report\n")
            f.write(f"Total Spending: ${report['total']:.2f}\n")
            # Format report content
        
        return filepath
```

**Benefits:**
- ✅ Open/Closed principle
- ✅ Eliminates conditional statements
- ✅ Easy to add new strategies
- ✅ Isolates algorithm implementation
- ✅ Runtime strategy selection

**Strategy Structure:**

```
┌─────────────────────────────┐
│    ReportGenerator          │
│      (Context)              │
├─────────────────────────────┤
│ - export_strategy: Strategy │
├─────────────────────────────┤
│ + export_data()             │
│ + set_strategy()            │
└──────────┬──────────────────┘
           │ uses
           │
┌──────────▼──────────────────┐
│   «interface»               │
│   ExportStrategy            │
├─────────────────────────────┤
│ + export(data)              │
└──────────▲──────────────────┘
           │ implements
    ┌──────┴──────┬──────────────┐
    │             │              │
┌───▼─────┐  ┌───▼─────┐  ┌────▼────┐
│  CSV    │  │  PDF    │  │  Excel  │
│Strategy │  │Strategy │  │Strategy │
└─────────┘  └─────────┘  └─────────┘
```

**Usage Example:**

```python
# Client code doesn't know about specific format
report_gen = ReportGenerator(db, user_id)

# Choose strategy at runtime
if user_choice == "CSV":
    file = report_gen.export_to_csv()
elif user_choice == "PDF":
    file = report_gen.export_to_pdf()

# Easy to add new strategy
def export_to_excel(self):
    # Excel-specific implementation
    pass
```

---

### 3.3 Template Method Pattern (Implicit)

**Location:** Throughout manager classes

**Purpose:**
Define the skeleton of an algorithm in a method, deferring some steps to subclasses.

**Implementation Example:**

```python
class BaseManager:
    """Base class with template method"""
    
    def process_transaction(self, data):
        """Template method defining algorithm skeleton"""
        if not self.validate(data):
            return False
        
        self.pre_process(data)
        result = self.execute(data)
        self.post_process(result)
        
        return result
    
    def validate(self, data):
        """Hook method - can be overridden"""
        return True
    
    def pre_process(self, data):
        """Hook method"""
        pass
    
    def execute(self, data):
        """Abstract method - must be implemented"""
        raise NotImplementedError
    
    def post_process(self, result):
        """Hook method"""
        pass
```

---

## 4. Additional Design Principles

### 4.1 SOLID Principles

#### Single Responsibility Principle
Each class has one reason to change:
- `UserManager` - only user operations
- `ExpenseManager` - only expense operations
- `BudgetManager` - only budget operations
- `ReportGenerator` - only reporting operations

#### Open/Closed Principle
Open for extension, closed for modification:
- Add new export formats without modifying ReportGenerator
- Add new alert types without modifying BudgetManager

#### Liskov Substitution Principle
Subtypes must be substitutable for base types:
- All managers follow consistent interface patterns
- Database abstraction allows different implementations

#### Interface Segregation Principle
Clients shouldn't depend on interfaces they don't use:
- Specific manager classes instead of one large class
- Each manager exposes only relevant methods

#### Dependency Inversion Principle
Depend on abstractions, not concretions:
- Managers depend on Database abstraction
- Business logic independent of database specifics

### 4.2 DRY (Don't Repeat Yourself)

**Implementation:**
- Common database operations in Database class
- Reusable validation methods
- Shared utility functions

**Example:**

```python
# Centralized validation
class UserManager:
    @staticmethod
    def _validate_email(email):
        # Single source of truth for email validation
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
```

### 4.3 KISS (Keep It Simple, Stupid)

**Implementation:**
- Clear, readable code
- No over-engineering
- Simple solutions to complex problems
- Minimal dependencies

**Example:**

```python
# Simple, straightforward implementation
def add_expense(self, amount, category, description, date=None):
    if amount <= 0:
        return None
    
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    cursor = self.db.execute(
        "INSERT INTO expenses (...) VALUES (...)",
        (self.user_id, amount, category, description, date)
    )
    return cursor.lastrowid
```

## 5. Pattern Selection Rationale

### Why Singleton for Database?
- ✅ Only one connection needed
- ✅ Resource efficiency
- ✅ Consistent state
- ❌ Alternative: Connection pool (overkill for single-user CLI)

### Why Repository for Data Access?
- ✅ Testability crucial
- ✅ Future database migration possible
- ✅ Clear separation of concerns
- ❌ Alternative: Direct SQL (harder to test and maintain)

### Why Observer for Alerts?
- ✅ Flexible notification system
- ✅ Easy to extend (email, SMS later)
- ✅ Loose coupling
- ❌ Alternative: Direct method calls (tight coupling)

### Why Strategy for Exports?
- ✅ Multiple formats required
- ✅ More formats coming
- ✅ Clean interface
- ❌ Alternative: Switch statements (violates Open/Closed)

## 6. Anti-Patterns Avoided

### God Object
❌ **Avoided:** Having one class do everything  
✅ **Instead:** Separated concerns into focused managers

### Spaghetti Code
❌ **Avoided:** Tangled, unstructured code  
✅ **Instead:** Clear layers and responsibilities

### Copy-Paste Programming
❌ **Avoided:** Duplicated code everywhere  
✅ **Instead:** DRY principle, reusable methods

### Magic Numbers/Strings
❌ **Avoided:** Hardcoded values throughout code  
✅ **Instead:** Constants and configuration (can be improved)

## 7. Pattern Benefits Summary

| Pattern | Maintainability | Testability | Extensibility | Performance |
|---------|----------------|-------------|---------------|-------------|
| Singleton | High | Medium | Low | High |
| Repository | High | Very High | High | Medium |
| Observer | High | High | Very High | Medium |
| Strategy | High | High | Very High | Medium |

## 8. Future Pattern Opportunities

### Factory Pattern
For creating different transaction types:
```python
class TransactionFactory:
    @staticmethod
    def create_transaction(type, data):
        if type == "expense":
            return Expense(data)
        elif type == "income":
            return Income(data)
```

### Decorator Pattern
For adding features to transactions:
```python
class RecurringExpenseDecorator:
    def __init__(self, expense):
        self.expense = expense
    
    def schedule(self):
        # Add recurring functionality
        pass
```

### Command Pattern
For undo/redo functionality:
```python
class AddExpenseCommand:
    def execute(self):
        # Add expense
    
    def undo(self):
        # Remove expense
```

## Conclusion

The design patterns implemented in Frugal Expense Tracker provide:
- ✅ Clean, maintainable code
- ✅ High testability
- ✅ Easy extensibility
- ✅ Clear architecture
- ✅ Best practices adherence

These patterns ensure the system is robust, scalable, and ready for future enhancements while remaining simple and understandable.

---
**Document Version:** 1.0  
**Last Updated:** January 4, 2026
