# System Architecture - Frugal Expense Tracker

## Document Information
- **Version:** 1.0
- **Date:** January 4, 2026
- **Author:** Software Engineering Team

## 1. Architecture Overview

### 1.1 Architecture Style
The Frugal Expense Tracker follows a **Layered Architecture** pattern with clear separation of concerns:

```
┌─────────────────────────────────────────┐
│        Presentation Layer               │
│     (CLI Interface - main.py)           │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│        Business Logic Layer             │
│  ┌──────────────────────────────────┐  │
│  │  UserManager                     │  │
│  │  ExpenseManager                  │  │
│  │  BudgetManager                   │  │
│  │  ReportGenerator                 │  │
│  └──────────────────────────────────┘  │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│        Data Access Layer                │
│           (Database)                    │
│   - Singleton Pattern                   │
│   - Connection Management               │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│        Data Storage Layer               │
│         (SQLite Database)               │
└─────────────────────────────────────────┘
```

### 1.2 Key Architectural Principles

1. **Separation of Concerns**
   - Each layer has specific responsibilities
   - Clear boundaries between layers
   - Minimal coupling between components

2. **Single Responsibility Principle**
   - Each class has one reason to change
   - Focused, cohesive modules

3. **Dependency Inversion**
   - High-level modules depend on abstractions
   - Database accessed through abstraction layer

4. **Open/Closed Principle**
   - Open for extension (new features)
   - Closed for modification (existing code)

## 2. Component Architecture

### 2.1 Main Components

#### Main Application (main.py)
**Responsibilities:**
- User interface management
- Application flow control
- Menu navigation
- User input handling

**Dependencies:**
- All business logic managers
- Database (indirect through managers)

#### Database (database.py)
**Pattern:** Singleton  
**Responsibilities:**
- Database connection management
- Table creation and schema management
- Query execution
- Connection lifecycle

**Design Decisions:**
- Singleton ensures single connection instance
- Row factory for dict-like access
- Parameterized queries prevent SQL injection

#### UserManager (user_manager.py)
**Pattern:** Service Layer  
**Responsibilities:**
- User registration
- Authentication
- Password hashing and validation
- Profile management

**Security Features:**
- Password hashing (SHA-256)
- Email validation
- Password strength enforcement

#### ExpenseManager (expense_manager.py)
**Pattern:** Repository  
**Responsibilities:**
- Expense CRUD operations
- Filtering and searching
- Spending calculations
- Category-based aggregation

**Features:**
- Comprehensive filtering (date, category, amount)
- Aggregation functions
- Data validation

#### BudgetManager (budget_manager.py)
**Pattern:** Observer (for alerts)  
**Responsibilities:**
- Budget setting and retrieval
- Spending tracking
- Alert generation
- Budget vs actual comparison

**Alert System:**
- 80% threshold warning
- 100% exceeded alert
- Real-time monitoring

#### ReportGenerator (report_generator.py)
**Pattern:** Strategy (for export formats)  
**Responsibilities:**
- Report generation
- Trend analysis
- Data export (CSV, PDF)
- Statistical calculations

**Export Formats:**
- CSV for data portability
- Text/PDF for reports
- Extensible for new formats

## 3. Data Architecture

### 3.1 Database Schema

```sql
┌─────────────────────────────────────┐
│              users                  │
├─────────────────────────────────────┤
│ id (PK)          INTEGER            │
│ username         TEXT                │
│ email (UNIQUE)   TEXT                │
│ password_hash    TEXT                │
│ created_at       TIMESTAMP           │
└─────────────────────────────────────┘
                   │
                   │ 1:N
                   ├─────────────────────────────┐
                   │                             │
┌──────────────────┴──────┐     ┌────────────────┴─────────┐
│      expenses           │     │       budgets            │
├─────────────────────────┤     ├──────────────────────────┤
│ id (PK)       INTEGER   │     │ id (PK)      INTEGER     │
│ user_id (FK)  INTEGER   │     │ user_id (FK) INTEGER     │
│ amount        REAL      │     │ category     TEXT        │
│ category      TEXT      │     │ amount       REAL        │
│ description   TEXT      │     │ month        TEXT        │
│ date          TEXT      │     │ UNIQUE(user_id,          │
│ created_at    TIMESTAMP │     │        category, month)  │
└─────────────────────────┘     └──────────────────────────┘

┌─────────────────────────────────────┐
│           categories                │
├─────────────────────────────────────┤
│ id (PK)          INTEGER            │
│ user_id          INTEGER (nullable) │
│ name             TEXT                │
│ is_default       BOOLEAN            │
│ UNIQUE(user_id, name)               │
└─────────────────────────────────────┘
```

### 3.2 Data Flow

**Adding an Expense:**
```
User Input → Main.py → ExpenseManager → Database → SQLite
                ↓
          BudgetManager (check alerts)
```

**Generating Report:**
```
User Request → Main.py → ReportGenerator → Database → SQLite
                                   ↓
                            Data Processing
                                   ↓
                              Formatted Output
```

## 4. Design Patterns Implementation

### 4.1 Singleton Pattern (Database)

**Purpose:** Ensure single database connection  
**Implementation:**
```python
class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize_db()
        return cls._instance
```

**Benefits:**
- Single connection reduces overhead
- Consistent state across application
- Easy connection management

### 4.2 Repository Pattern (ExpenseManager)

**Purpose:** Abstract data access logic  
**Benefits:**
- Separates business logic from data access
- Easier to test (can mock repository)
- Can switch databases without changing business logic

### 4.3 Observer Pattern (Budget Alerts)

**Purpose:** Notify when budget thresholds reached  
**Implementation:**
- BudgetManager monitors spending
- Triggers alerts at 80% and 100%
- Decoupled notification system

### 4.4 Strategy Pattern (Export Formats)

**Purpose:** Different export algorithms  
**Implementation:**
- CSV export strategy
- PDF export strategy
- Easily add new formats

## 5. Security Architecture

### 5.1 Authentication Flow

```
User Input (email + password)
        ↓
Password → SHA-256 Hash
        ↓
Hash → Database Query
        ↓
Match? → Create Session
        ↓
     User Object
```

### 5.2 Authorization

**Data Isolation:**
- All queries filtered by user_id
- Foreign key constraints
- No cross-user data access

**Query Example:**
```sql
SELECT * FROM expenses 
WHERE user_id = ? AND id = ?
```

### 5.3 Security Measures

1. **Password Security**
   - Hashed with SHA-256
   - Never stored in plain text
   - Strength validation enforced

2. **SQL Injection Prevention**
   - Parameterized queries only
   - No string concatenation
   - Input validation

3. **Data Validation**
   - Email format validation
   - Positive amounts only
   - Date format validation

## 6. Scalability Considerations

### 6.1 Current Architecture (Small Scale)
- SQLite for simplicity
- Single-threaded application
- Local file storage

### 6.2 Future Scaling Options

**Database Migration:**
```
SQLite → PostgreSQL/MySQL
- Minimal code changes
- Repository pattern facilitates switch
- Connection string configuration
```

**Horizontal Scaling:**
- Stateless business logic
- Session management externalization
- Load balancer compatible

**Caching Layer:**
```
Application → Redis Cache → Database
- Frequently accessed data cached
- Budget status caching
- Report caching
```

## 7. Error Handling Strategy

### 7.1 Error Categories

1. **Validation Errors**
   - User-friendly messages
   - No exception throwing
   - Return False/None

2. **Database Errors**
   - Catch and log
   - Graceful degradation
   - User notification

3. **System Errors**
   - Log with stack trace
   - Display generic error
   - Prevent data corruption

### 7.2 Error Flow

```
User Action → Validation → Business Logic → Database
     ↓            ↓              ↓             ↓
 Invalid?    Validation     Exception?    Connection
              Error          Caught         Error?
     ↓            ↓              ↓             ↓
User Message  Return False   Log Error   Retry/Fail
```

## 8. Testing Architecture

### 8.1 Test Pyramid

```
        ┌─────────────┐
        │   E2E Tests │ (Integration)
        │     20%     │
        ├─────────────┤
        │ Integration │ (Workflows)
        │     30%     │
        ├─────────────┤
        │ Unit Tests  │ (Functions)
        │     50%     │
        └─────────────┘
```

### 8.2 Test Structure

**Unit Tests:**
- Each manager tested independently
- Mock database connections
- Fast execution (< 1s)

**Integration Tests:**
- Test component interactions
- Real database (test instance)
- Verify data flow

**System Tests:**
- End-to-end workflows
- User story validation
- Complete feature testing

## 9. Deployment Architecture

### 9.1 File Structure

```
Frugal Testing/
├── src/               # Source code
│   ├── main.py
│   ├── database.py
│   ├── user_manager.py
│   ├── expense_manager.py
│   ├── budget_manager.py
│   └── report_generator.py
├── tests/             # Test suite
├── data/              # Database files (runtime)
├── exports/           # Generated exports (runtime)
├── docs/              # Documentation
├── requirements.txt   # Dependencies
└── README.md         # Project overview
```

### 9.2 Deployment Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Initialization**
   - Automatic on first run
   - Creates data/ directory
   - Initializes schema

3. **Run Application**
   ```bash
   python src/main.py
   ```

## 10. Performance Architecture

### 10.1 Optimization Strategies

**Database:**
- Indexed user_id on all tables
- Indexed date fields for filtering
- Compound indexes on common queries

**Caching:**
- Budget status cached for session
- Category list cached
- Report results cacheable

**Query Optimization:**
- Batch operations where possible
- Limit result sets
- Pagination for large lists

### 10.2 Performance Targets

| Operation | Target | Strategy |
|-----------|--------|----------|
| Login | < 500ms | Indexed query |
| Add Expense | < 100ms | Direct INSERT |
| View Expenses | < 200ms | Indexed SELECT |
| Generate Report | < 1s | Optimized aggregation |
| Export CSV | < 2s | Streaming write |

## 11. Monitoring and Logging

### 11.1 Logging Strategy

**Application Logs:**
- User authentication attempts
- Database operations
- Error occurrences
- Performance metrics

**Log Levels:**
- DEBUG: Development information
- INFO: General operations
- WARNING: Potential issues
- ERROR: Failures requiring attention

### 11.2 Monitoring Points

- Database connection status
- Query execution times
- User session duration
- Error rates
- Resource usage

## 12. Future Architecture Enhancements

### 12.1 Web Application

```
Browser → Web Server → API Layer → Business Logic → Database
                ↓
          REST/GraphQL API
                ↓
          Authentication
                ↓
          JSON Responses
```

### 12.2 Mobile Application

```
Mobile App → API Gateway → Microservices → Databases
                ↓
          JWT Authentication
                ↓
          Push Notifications
```

### 12.3 Microservices Architecture

```
API Gateway
    ├── User Service (Authentication)
    ├── Expense Service (CRUD)
    ├── Budget Service (Monitoring)
    └── Report Service (Analytics)
```

## 13. Conclusion

The Frugal Expense Tracker architecture provides:
- ✅ Clear separation of concerns
- ✅ Scalability foundation
- ✅ Security by design
- ✅ Testability at all levels
- ✅ Maintainability through patterns
- ✅ Performance optimization
- ✅ Future extensibility

The layered architecture with design patterns ensures the system is robust, maintainable, and ready for future enhancements while meeting all current requirements.

---
**Document Version:** 1.0  
**Last Updated:** January 4, 2026  
**Status:** Approved
