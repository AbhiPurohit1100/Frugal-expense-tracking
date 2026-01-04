# UML and System Diagrams

## Class Diagram

```
┌─────────────────────────────────────────────┐
│              Database                       │
│              (Singleton)                    │
├─────────────────────────────────────────────┤
│ - _instance: Database                       │
│ - _connection: Connection                   │
├─────────────────────────────────────────────┤
│ + __new__(): Database                       │
│ + get_connection(): Connection              │
│ + execute(query, params): Cursor            │
│ + fetchone(query, params): Row              │
│ + fetchall(query, params): List[Row]        │
│ + close(): void                             │
└─────────────────────────────────────────────┘
                        △
                        │ uses
        ┌───────────────┼───────────────┬─────────────────┐
        │               │               │                 │
┌───────▼────────┐ ┌───▼──────────┐ ┌──▼──────────┐ ┌───▼────────────┐
│ UserManager    │ │ExpenseManager│ │BudgetManager│ │ReportGenerator │
├────────────────┤ ├──────────────┤ ├─────────────┤ ├────────────────┤
│- db: Database  │ │- db: Database│ │- db: Database│ │- db: Database  │
│                │ │- user_id: int│ │- user_id: int│ │- user_id: int  │
├────────────────┤ ├──────────────┤ ├─────────────┤ ├────────────────┤
│+ register()    │ │+ add_expense│ │+ set_budget()│ │+ generate_     │
│+ authenticate()│ │+ get_expenses│ │+ get_budget()│ │  monthly_      │
│+ get_user()    │ │+ update_     │ │+ check_     │ │  report()      │
│+ update_       │ │  expense()   │ │  budget_    │ │+ get_spending_ │
│  profile()     │ │+ delete_     │ │  alert()    │ │  trends()      │
│                │ │  expense()   │ │             │ │+ export_to_csv│
│                │ │+ get_total_  │ │             │ │+ export_to_pdf│
│                │ │  spending()  │ │             │ │                │
└────────────────┘ └──────────────┘ └─────────────┘ └────────────────┘
        △                △                 △                 △
        │                │                 │                 │
        └────────────────┴─────────────────┴─────────────────┘
                               │
                               │ used by
                    ┌──────────▼──────────┐
                    │  FrugalExpenseTracker│
                    │     (Main App)       │
                    ├──────────────────────┤
                    │ - db: Database       │
                    │ - user_manager       │
                    │ - expense_manager    │
                    │ - budget_manager     │
                    │ - report_generator   │
                    │ - current_user       │
                    ├──────────────────────┤
                    │ + run()              │
                    │ + show_auth_menu()   │
                    │ + show_main_menu()   │
                    │ + login()            │
                    │ + register()         │
                    │ + add_expense()      │
                    │ + view_expenses()    │
                    │ + set_budget()       │
                    │ + generate_report()  │
                    └──────────────────────┘
```

## Sequence Diagram: Add Expense with Budget Alert

```
User    Main    ExpenseManager    BudgetManager    Database
 │       │            │                 │              │
 │──1.Add────────────────────────────────────────────→│
 │    Expense   │    │                 │              │
 │       │──2.Validate──→               │              │
 │       │      Input   │               │              │
 │       │      │       │               │              │
 │       │──3.add_expense()──→          │              │
 │       │              │               │              │
 │       │              │──4.INSERT──────────────────→│
 │       │              │     expense   │             │
 │       │              │←──5.expense_id──────────────│
 │       │              │               │             │
 │       │←─6.expense_id────────────────│             │
 │       │              │               │             │
 │       │──7.check_budget_alert()──────→             │
 │       │              │               │             │
 │       │              │               │──8.SELECT──→│
 │       │              │               │   budget   │
 │       │              │               │←─9.budget──│
 │       │              │               │            │
 │       │              │               │──10.SELECT→│
 │       │              │               │    spending│
 │       │              │               │←11.total───│
 │       │              │               │            │
 │       │              │               │12.Calculate│
 │       │              │               │   percentage│
 │       │              │               │            │
 │       │←─13.alert_message─────────────────────────│
 │       │      (if threshold reached)  │            │
 │       │              │                │            │
 │←14.Display──────────────────────────────────────→│
 │    Confirmation & Alert│              │           │
```

## Use Case Diagram

```
                    Frugal Expense Tracker System
    ┌──────────────────────────────────────────────────┐
    │                                                  │
    │  ┌──────────────┐                               │
    │  │   Register   │                               │
    │  └──────┬───────┘                               │
    │         │                                        │
    │  ┌──────▼───────┐                               │
    │  │    Login     │                               │
    │  └──────┬───────┘                               │
    │         │                                        │
┌───┴─┐   ┌──▼───────────┐                            │
│User │───│ Add Expense  │                            │
└─────┘   └──┬───────────┘                            │
    │        │                                         │
    │     ┌──▼──────────┐     ┌───────────────┐      │
    │     │View Expenses│─────│Filter Expenses│      │
    │     └─────────────┘     └───────────────┘      │
    │        │                                         │
    │     ┌──▼──────────┐                             │
    │     │Edit Expense │                             │
    │     └─────────────┘                             │
    │        │                                         │
    │     ┌──▼──────────┐                             │
    │     │Delete       │                             │
    │     │Expense      │                             │
    │     └─────────────┘                             │
    │        │                                         │
    │     ┌──▼──────────┐                             │
    │     │Set Budget   │                             │
    │     └──┬──────────┘                             │
    │        │                                         │
    │     ┌──▼──────────┐                             │
    │     │View Budget  │◄────┐                       │
    │     │Status       │     │                       │
    │     └─────────────┘     │includes               │
    │        │                │                        │
    │        │          ┌─────┴────────┐              │
    │        │          │Receive Budget│              │
    │        │          │   Alerts     │              │
    │        │          └──────────────┘              │
    │     ┌──▼──────────┐                             │
    │     │Generate     │                             │
    │     │Report       │                             │
    │     └──┬──────────┘                             │
    │        │                                         │
    │     ┌──▼──────────┐                             │
    │     │View Spending│                             │
    │     │Trends       │                             │
    │     └─────────────┘                             │
    │        │                                         │
    │     ┌──▼──────────┐     ┌───────────┐           │
    │     │Export Data  │─────│Export CSV │           │
    │     └─────────────┘     └───────────┘           │
    │                         ┌───────────┐           │
    │                     ────│Export PDF │           │
    │                         └───────────┘           │
    └──────────────────────────────────────────────────┘
```

## Component Diagram

```
┌────────────────────────────────────────────────────┐
│                 Presentation Layer                 │
│  ┌──────────────────────────────────────────────┐ │
│  │           CLI Interface (main.py)            │ │
│  └───────────────────┬──────────────────────────┘ │
└────────────────────────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────┐
│               Business Logic Layer                 │
│  ┌──────────────┐  ┌──────────────┐               │
│  │UserManager   │  │ExpenseManager│               │
│  └──────────────┘  └──────────────┘               │
│  ┌──────────────┐  ┌──────────────┐               │
│  │BudgetManager │  │ReportGenerator│              │
│  └──────────────┘  └──────────────┘               │
└────────────────────────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────┐
│                Data Access Layer                   │
│  ┌──────────────────────────────────────────────┐ │
│  │        Database (Singleton Pattern)          │ │
│  │  - Connection Management                     │ │
│  │  - Query Execution                           │ │
│  │  - Schema Management                         │ │
│  └──────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────┐
│                 Data Storage Layer                 │
│  ┌──────────────────────────────────────────────┐ │
│  │            SQLite Database                    │ │
│  │  Tables: users, expenses, budgets, categories│ │
│  └──────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────┘
```

## State Diagram: Application Session

```
                  ┌───────────┐
                  │  Initial  │
                  └─────┬─────┘
                        │
                        ▼
              ┌─────────────────┐
              │ Authentication  │
              │     Menu        │
              └─────┬─────┬─────┘
                    │     │
            Register│     │Login
                    │     │
                    ▼     ▼
              ┌──────────────┐
          ┌──→│ Authenticated│←──┐
          │   │    Session   │   │
          │   └──────┬───────┘   │
          │          │            │
          │    ┌─────┴──────┐    │
          │    ▼            ▼    │
          │ ┌────────┐  ┌────────┐
          │ │Expense │  │Budget  │
          │ │Mgmt    │  │Mgmt    │
          │ └────────┘  └────────┘
          │    ▼            ▼    │
          │ ┌────────┐  ┌────────┐
          │ │Reports │  │Export  │
          │ └────────┘  └────────┘
          │       │         │    │
          │       └────┬────┘    │
          │            │         │
          └────────────┘         │
                                 │
                  Logout         │
                    │            │
                    ▼            │
              ┌──────────────┐  │
              │Authentication│  │
              │    Menu      │──┘
              └──────────────┘
                    │
                   Exit
                    │
                    ▼
              ┌──────────┐
              │Terminated│
              └──────────┘
```

## Deployment Diagram

```
┌────────────────────────────────────┐
│         User's Computer            │
│                                    │
│  ┌──────────────────────────────┐ │
│  │     Operating System         │ │
│  │  (Windows/macOS/Linux)       │ │
│  │                              │ │
│  │  ┌────────────────────────┐ │ │
│  │  │  Python Runtime 3.11+  │ │ │
│  │  │                        │ │ │
│  │  │  ┌──────────────────┐ │ │ │
│  │  │  │  Application     │ │ │ │
│  │  │  │   Process        │ │ │ │
│  │  │  │                  │ │ │ │
│  │  │  │  src/main.py     │ │ │ │
│  │  │  │  src/*.py        │ │ │ │
│  │  │  └──────────────────┘ │ │ │
│  │  │                        │ │ │
│  │  └────────────────────────┘ │ │
│  │                              │ │
│  │  ┌────────────────────────┐ │ │
│  │  │   File System          │ │ │
│  │  │                        │ │ │
│  │  │  data/frugal.db       │ │ │
│  │  │  (SQLite Database)     │ │ │
│  │  │                        │ │ │
│  │  │  exports/*.csv         │ │ │
│  │  │  exports/*.pdf         │ │ │
│  │  └────────────────────────┘ │ │
│  └──────────────────────────────┘ │
└────────────────────────────────────┘
```

## Data Flow Diagram: Budget Alert System

```
                    User Action
                         │
                         ▼
                  ┌──────────────┐
                  │ Add Expense  │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
                  │ Validate     │
                  │ Input        │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
             ┌────│Save to       │
             │    │Database      │
             │    └──────┬───────┘
             │           │
             │           ▼
             │    ┌──────────────┐
             │    │Retrieve      │
             │    │Budget        │
             │    └──────┬───────┘
             │           │
             │           ▼
             │    ┌──────────────┐
             │    │Calculate     │
             │    │Current       │
             │    │Spending      │
             │    └──────┬───────┘
             │           │
             │           ▼
             │    ┌──────────────┐
             │    │Compare       │
             │    │Percentage    │
             │    └──────┬───────┘
             │           │
             │      ┌────┴────┐
             │      ▼         ▼
             │  < 80%      ≥ 80%
             │      │         │
             ▼      │         ▼
    ┌──────────┐   │  ┌──────────────┐
    │No Alert  │   │  │Generate Alert│
    └──────────┘   │  └──────┬───────┘
                   │         │
                   │         ▼
                   │  ┌──────────────┐
                   │  │Display Alert │
                   │  │to User       │
                   │  └──────────────┘
                   │
                   ▼
           ┌───────────────┐
           │Return to      │
           │Main Menu      │
           └───────────────┘
```

## Package Diagram

```
┌──────────────────────────────────────────┐
│            frugal_tracker                │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │          main                      │ │
│  │     (Application Entry)            │ │
│  └────────────────────────────────────┘ │
│                │                         │
│                │ uses                    │
│                ▼                         │
│  ┌────────────────────────────────────┐ │
│  │          managers                  │ │
│  │                                    │ │
│  │  ┌──────────────┐ ┌─────────────┐ │ │
│  │  │user_manager  │ │expense_     │ │ │
│  │  │              │ │manager      │ │ │
│  │  └──────────────┘ └─────────────┘ │ │
│  │  ┌──────────────┐ ┌─────────────┐ │ │
│  │  │budget_manager│ │report_      │ │ │
│  │  │              │ │generator    │ │ │
│  │  └──────────────┘ └─────────────┘ │ │
│  └────────────────────────────────────┘ │
│                │                         │
│                │ uses                    │
│                ▼                         │
│  ┌────────────────────────────────────┐ │
│  │         database                   │ │
│  │     (Data Access Layer)            │ │
│  └────────────────────────────────────┘ │
│                │                         │
│                │ connects to             │
│                ▼                         │
│  ┌────────────────────────────────────┐ │
│  │         SQLite DB                  │ │
│  │        (frugal.db)                 │ │
│  └────────────────────────────────────┘ │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│              tests                       │
│                                          │
│  ┌──────────────┐ ┌─────────────────┐  │
│  │test_user_    │ │test_expense_    │  │
│  │manager       │ │manager          │  │
│  └──────────────┘ └─────────────────┘  │
│  ┌──────────────┐ ┌─────────────────┐  │
│  │test_budget_  │ │test_integration │  │
│  │manager       │ │                 │  │
│  └──────────────┘ └─────────────────┘  │
└──────────────────────────────────────────┘
```

## Activity Diagram: Generate Monthly Report

```
        ┌─────────┐
        │ Start   │
        └────┬────┘
             │
             ▼
    ┌────────────────┐
    │ User selects   │
    │ Generate Report│
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Input month    │
    │ (or use current│
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Query expenses │
    │ for month      │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Calculate total│
    │ spending       │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Group by       │
    │ category       │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Calculate      │
    │ percentages    │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Format report  │
    │ output         │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Display report │
    │ to user        │
    └────────┬───────┘
             │
             ▼
        ┌────────┐
        │  End   │
        └────────┘
```

---

**Document Type:** UML and System Diagrams  
**Version:** 1.0  
**Date:** January 4, 2026  
**Status:** Complete

These diagrams illustrate the complete system architecture, data flows, component interactions, and use cases for the Frugal Expense Tracker application.
