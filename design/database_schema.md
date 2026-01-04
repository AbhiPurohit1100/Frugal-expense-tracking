# Database Schema - Frugal Expense Tracker

## Document Information
- **Version:** 1.0
- **Date:** January 4, 2026
- **Database:** SQLite 3.35+

## Overview
This document describes the complete database schema for the Frugal Expense Tracker application, including table structures, relationships, constraints, and indexes.

## Schema Diagram

```
┌─────────────────────────────────────────┐
│              USERS                      │
├─────────────────────────────────────────┤
│ • id (PK)                    INTEGER    │
│   username                   TEXT       │
│   email (UNIQUE)             TEXT       │
│   password_hash              TEXT       │
│   created_at                 TIMESTAMP  │
└────────────────┬────────────────────────┘
                 │ 1
                 │
          ┌──────┴──────┬─────────────────┐
          │             │                 │
          │ N           │ N               │ N
┌─────────▼──────┐ ┌────▼───────┐ ┌──────▼─────────┐
│   EXPENSES     │ │  BUDGETS   │ │  CATEGORIES    │
├────────────────┤ ├────────────┤ ├────────────────┤
│ • id (PK)      │ │ • id (PK)  │ │ • id (PK)      │
│ • user_id (FK) │ │ • user_id  │ │   user_id      │
│   amount       │ │   category │ │   name         │
│   category     │ │   amount   │ │   is_default   │
│   description  │ │   month    │ └────────────────┘
│   date         │ └────────────┘
│   created_at   │
└────────────────┘

Legend:
• = Primary Key or Foreign Key
PK = Primary Key
FK = Foreign Key
UNIQUE = Unique Constraint
```

## Table Specifications

### 1. USERS Table

**Purpose:** Store user account information for authentication and authorization.

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Column Specifications:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| username | TEXT | NOT NULL | User's display name |
| email | TEXT | UNIQUE, NOT NULL | User's email (login credential) |
| password_hash | TEXT | NOT NULL | SHA-256 hashed password |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |

**Indexes:**
```sql
CREATE UNIQUE INDEX idx_users_email ON users(email);
```

**Business Rules:**
- Email must be unique across system
- Password stored as hash only (SHA-256)
- Username required but can be non-unique
- Created timestamp auto-generated

**Sample Data:**
```sql
INSERT INTO users (username, email, password_hash) VALUES
('John Doe', 'john@example.com', 'hash_here'),
('Jane Smith', 'jane@example.com', 'hash_here');
```

---

### 2. EXPENSES Table

**Purpose:** Store individual expense transactions for each user.

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    date TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Column Specifications:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique expense identifier |
| user_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to users table |
| amount | REAL | NOT NULL, CHECK > 0 | Expense amount (positive) |
| category | TEXT | NOT NULL | Expense category |
| description | TEXT | NULLABLE | Optional expense description |
| date | TEXT | NOT NULL | Expense date (YYYY-MM-DD) |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |

**Indexes:**
```sql
CREATE INDEX idx_expenses_user_id ON expenses(user_id);
CREATE INDEX idx_expenses_date ON expenses(date);
CREATE INDEX idx_expenses_category ON expenses(category);
CREATE INDEX idx_expenses_user_date ON expenses(user_id, date);
```

**Foreign Keys:**
```sql
FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
```
- **ON DELETE CASCADE:** When user is deleted, all their expenses are deleted

**Business Rules:**
- Amount must be positive (validation in application)
- Date stored as TEXT in ISO format (YYYY-MM-DD)
- Category must match predefined or custom categories
- Description is optional
- Each expense belongs to exactly one user

**Common Queries:**

```sql
-- Get all expenses for user
SELECT * FROM expenses 
WHERE user_id = ? 
ORDER BY date DESC, created_at DESC;

-- Get expenses by category
SELECT * FROM expenses 
WHERE user_id = ? AND category = ?
ORDER BY date DESC;

-- Get expenses in date range
SELECT * FROM expenses 
WHERE user_id = ? 
  AND date >= ? 
  AND date <= ?
ORDER BY date DESC;

-- Total spending by category
SELECT category, SUM(amount) as total
FROM expenses
WHERE user_id = ?
GROUP BY category
ORDER BY total DESC;
```

**Sample Data:**
```sql
INSERT INTO expenses (user_id, amount, category, description, date) VALUES
(1, 50.00, 'Food', 'Lunch at restaurant', '2026-01-04'),
(1, 30.00, 'Transport', 'Bus fare', '2026-01-04'),
(1, 100.00, 'Entertainment', 'Movie tickets', '2026-01-03');
```

---

### 3. BUDGETS Table

**Purpose:** Store monthly budget limits for each category and user.

```sql
CREATE TABLE budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    month TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE(user_id, category, month)
);
```

**Column Specifications:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique budget identifier |
| user_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to users table |
| category | TEXT | NOT NULL | Budget category |
| amount | REAL | NOT NULL, CHECK > 0 | Budget limit amount |
| month | TEXT | NOT NULL | Budget month (YYYY-MM) |

**Indexes:**
```sql
CREATE INDEX idx_budgets_user_id ON budgets(user_id);
CREATE INDEX idx_budgets_month ON budgets(month);
CREATE UNIQUE INDEX idx_budgets_user_cat_month 
    ON budgets(user_id, category, month);
```

**Constraints:**
```sql
UNIQUE(user_id, category, month)
```
- Ensures one budget per category per month per user
- Use INSERT OR REPLACE to update budgets

**Business Rules:**
- One budget per category per month per user
- Amount must be positive
- Month format: YYYY-MM (e.g., "2026-01")
- Category should match expense categories

**Common Queries:**

```sql
-- Get budget for category in month
SELECT * FROM budgets
WHERE user_id = ? 
  AND category = ? 
  AND month = ?;

-- Get all budgets for month
SELECT * FROM budgets
WHERE user_id = ? AND month = ?;

-- Budget vs actual spending
SELECT 
    b.category,
    b.amount as budget,
    COALESCE(SUM(e.amount), 0) as spent,
    b.amount - COALESCE(SUM(e.amount), 0) as remaining
FROM budgets b
LEFT JOIN expenses e 
    ON b.user_id = e.user_id 
    AND b.category = e.category
    AND strftime('%Y-%m', e.date) = b.month
WHERE b.user_id = ? AND b.month = ?
GROUP BY b.category, b.amount;
```

**Sample Data:**
```sql
INSERT INTO budgets (user_id, category, amount, month) VALUES
(1, 'Food', 500.00, '2026-01'),
(1, 'Transport', 200.00, '2026-01'),
(1, 'Entertainment', 300.00, '2026-01');
```

---

### 4. CATEGORIES Table

**Purpose:** Store predefined and custom expense categories.

```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    name TEXT NOT NULL,
    is_default BOOLEAN DEFAULT 0,
    UNIQUE(user_id, name)
);
```

**Column Specifications:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique category identifier |
| user_id | INTEGER | NULLABLE | NULL for default, user ID for custom |
| name | TEXT | NOT NULL | Category name |
| is_default | BOOLEAN | DEFAULT 0 | 1 for system categories, 0 for custom |

**Indexes:**
```sql
CREATE INDEX idx_categories_user_id ON categories(user_id);
CREATE UNIQUE INDEX idx_categories_user_name ON categories(user_id, name);
```

**Business Rules:**
- Default categories have user_id = NULL, is_default = 1
- Custom categories have user_id set, is_default = 0
- Category names must be unique per user
- Default categories: Food, Transport, Entertainment, Bills, Shopping, Other

**Initialization:**
```sql
INSERT INTO categories (user_id, name, is_default) VALUES
(NULL, 'Food', 1),
(NULL, 'Transport', 1),
(NULL, 'Entertainment', 1),
(NULL, 'Bills', 1),
(NULL, 'Shopping', 1),
(NULL, 'Other', 1);
```

**Common Queries:**

```sql
-- Get all categories for user (default + custom)
SELECT * FROM categories
WHERE user_id IS NULL OR user_id = ?
ORDER BY is_default DESC, name ASC;

-- Add custom category
INSERT INTO categories (user_id, name, is_default)
VALUES (?, ?, 0);
```

---

## Relationships

### 1. Users to Expenses (One-to-Many)
```
One user → Many expenses
users.id → expenses.user_id
CASCADE DELETE
```

### 2. Users to Budgets (One-to-Many)
```
One user → Many budgets
users.id → budgets.user_id
CASCADE DELETE
```

### 3. Users to Categories (One-to-Many)
```
One user → Many custom categories
users.id → categories.user_id
Optional relationship (NULL for default categories)
```

---

## Data Integrity Constraints

### Primary Keys
- All tables have auto-incrementing integer primary keys
- Ensures unique record identification
- Efficient indexing and joining

### Foreign Keys
- All child tables reference users table
- CASCADE DELETE ensures data cleanup
- Maintains referential integrity

### Unique Constraints
- `users.email` - One email per user
- `budgets(user_id, category, month)` - One budget per category per month
- `categories(user_id, name)` - Unique category names per user

### Check Constraints (Application Level)
- Expense amounts must be positive
- Budget amounts must be positive
- Date formats must be YYYY-MM-DD
- Month formats must be YYYY-MM

---

## Indexing Strategy

### Performance Indexes

```sql
-- User lookups (authentication)
CREATE UNIQUE INDEX idx_users_email ON users(email);

-- Expense queries (most common)
CREATE INDEX idx_expenses_user_id ON expenses(user_id);
CREATE INDEX idx_expenses_date ON expenses(date);
CREATE INDEX idx_expenses_category ON expenses(category);

-- Compound index for filtered queries
CREATE INDEX idx_expenses_user_date ON expenses(user_id, date);

-- Budget lookups
CREATE INDEX idx_budgets_user_id ON budgets(user_id);
CREATE INDEX idx_budgets_month ON budgets(month);
CREATE UNIQUE INDEX idx_budgets_user_cat_month 
    ON budgets(user_id, category, month);

-- Category lookups
CREATE INDEX idx_categories_user_id ON categories(user_id);
CREATE UNIQUE INDEX idx_categories_user_name 
    ON categories(user_id, name);
```

### Index Benefits
- Fast user authentication (email lookup)
- Quick expense filtering by user, date, category
- Efficient budget queries by month
- Optimized joins on foreign keys

---

## Query Optimization Examples

### Optimized Monthly Report Query
```sql
SELECT 
    e.category,
    COUNT(*) as count,
    SUM(e.amount) as total,
    AVG(e.amount) as average,
    MIN(e.amount) as min,
    MAX(e.amount) as max
FROM expenses e
WHERE e.user_id = ?
    AND e.date >= ?
    AND e.date < ?
GROUP BY e.category
ORDER BY total DESC;
```
**Uses:** `idx_expenses_user_date`

### Optimized Budget Status Query
```sql
SELECT 
    b.category,
    b.amount as budget,
    COALESCE(SUM(e.amount), 0) as spent,
    b.amount - COALESCE(SUM(e.amount), 0) as remaining,
    (COALESCE(SUM(e.amount), 0) / b.amount * 100) as percentage
FROM budgets b
LEFT JOIN expenses e 
    ON b.user_id = e.user_id 
    AND b.category = e.category
    AND strftime('%Y-%m', e.date) = b.month
WHERE b.user_id = ? 
    AND b.month = ?
GROUP BY b.id, b.category, b.amount
ORDER BY b.category;
```
**Uses:** `idx_budgets_user_cat_month`, `idx_expenses_user_date`

---

## Data Migration Considerations

### SQLite to PostgreSQL Migration

```sql
-- PostgreSQL equivalent schema
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    amount DECIMAL(10,2) NOT NULL CHECK (amount > 0),
    category VARCHAR(50) NOT NULL,
    description TEXT,
    date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Add indexes same as SQLite
```

**Key Changes:**
- INTEGER → SERIAL for auto-increment
- REAL → DECIMAL(10,2) for precision
- TEXT (date) → DATE type
- TIMESTAMP behavior identical

---

## Backup and Recovery

### Backup Strategy
```bash
# SQLite backup
sqlite3 data/frugal.db ".backup backup_$(date +%Y%m%d).db"

# Export to SQL
sqlite3 data/frugal.db ".dump" > backup.sql
```

### Recovery
```bash
# Restore from backup
cp backup_20260104.db data/frugal.db

# Restore from SQL dump
sqlite3 data/frugal.db < backup.sql
```

---

## Security Considerations

### Password Storage
- Never store plain text passwords
- Use SHA-256 hashing (or better: bcrypt/Argon2)
- Salt passwords before hashing (future enhancement)

### SQL Injection Prevention
```python
# Always use parameterized queries
cursor.execute("SELECT * FROM users WHERE email = ?", (email,))

# NEVER use string formatting
# cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")  # UNSAFE!
```

### Data Isolation
```python
# Always filter by user_id
"SELECT * FROM expenses WHERE user_id = ? AND id = ?"
```

---

## Performance Metrics

### Expected Performance

| Operation | Expected Time | Index Used |
|-----------|---------------|------------|
| User login | < 10ms | idx_users_email |
| Add expense | < 5ms | Primary key |
| List expenses | < 50ms | idx_expenses_user_date |
| Monthly report | < 100ms | Multiple indexes |
| Budget check | < 20ms | idx_budgets_user_cat_month |

### Optimization Tips
- Use EXPLAIN QUERY PLAN to analyze queries
- Regularly run VACUUM to optimize database
- Monitor database size and growth
- Archive old data if needed

---

## Schema Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-01-04 | Initial schema design |

---

**Document Status:** Approved  
**Last Updated:** January 4, 2026
