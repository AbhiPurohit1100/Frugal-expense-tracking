# User Stories - Frugal Expense Tracker

## Document Information
- **Version:** 1.0
- **Date:** January 4, 2026

## Epic 1: User Account Management

### US-001: User Registration
**As a** new user  
**I want to** create an account  
**So that** I can start tracking my expenses

**Acceptance Criteria:**
- User can register with email and password
- Email must be unique
- Password must meet security requirements (min 8 characters, 1 uppercase, 1 number)
- Confirmation email is sent upon registration
- User is redirected to login page after successful registration

**Story Points:** 5  
**Priority:** High

### US-002: User Login
**As a** registered user  
**I want to** log into my account  
**So that** I can access my expense data

**Acceptance Criteria:**
- User can login with email and password
- Invalid credentials show appropriate error message
- Successful login redirects to dashboard
- Session remains active for 24 hours
- "Remember me" option available

**Story Points:** 3  
**Priority:** High

### US-003: Password Recovery
**As a** user who forgot my password  
**I want to** reset it  
**So that** I can regain access to my account

**Acceptance Criteria:**
- User can request password reset via email
- Reset link expires after 1 hour
- User can set a new password
- Old password is invalidated after reset
- Confirmation email sent after successful reset

**Story Points:** 5  
**Priority:** Medium

## Epic 2: Expense Tracking

### US-004: Add Expense
**As a** user  
**I want to** record a new expense  
**So that** I can track my spending

**Acceptance Criteria:**
- User can enter amount, category, date, and description
- Date defaults to today
- Amount must be positive
- Category must be selected from available options
- Expense is immediately visible in expense list
- Success confirmation is displayed

**Story Points:** 5  
**Priority:** High

### US-005: View Expenses
**As a** user  
**I want to** see all my expenses  
**So that** I can review my spending history

**Acceptance Criteria:**
- Expenses displayed in reverse chronological order
- Each expense shows date, amount, category, and description
- List is paginated (20 items per page)
- Total spending amount is displayed
- Empty state shown when no expenses exist

**Story Points:** 3  
**Priority:** High

### US-006: Edit Expense
**As a** user  
**I want to** modify an existing expense  
**So that** I can correct mistakes

**Acceptance Criteria:**
- User can click edit on any expense
- All fields are editable
- Changes are saved immediately
- Update timestamp is recorded
- Success confirmation is displayed

**Story Points:** 3  
**Priority:** Medium

### US-007: Delete Expense
**As a** user  
**I want to** remove an expense  
**So that** I can clean up incorrect entries

**Acceptance Criteria:**
- User can delete any expense
- Confirmation dialog is shown before deletion
- Deleted expense is immediately removed from list
- Deletion cannot be undone (with warning)
- Success confirmation is displayed

**Story Points:** 2  
**Priority:** Medium

### US-008: Filter Expenses
**As a** user  
**I want to** filter my expenses by date and category  
**So that** I can find specific transactions

**Acceptance Criteria:**
- User can filter by date range
- User can filter by one or multiple categories
- User can filter by amount range
- Filters can be combined
- Filter results update in real-time
- Clear filters option available

**Story Points:** 5  
**Priority:** High

## Epic 3: Budget Management

### US-009: Set Monthly Budget
**As a** user  
**I want to** set a monthly budget  
**So that** I can control my spending

**Acceptance Criteria:**
- User can set overall monthly budget amount
- User can set category-specific budgets
- Budget amount must be positive
- Budget applies to current and future months
- User can view budget history

**Story Points:** 5  
**Priority:** High

### US-010: View Budget Status
**As a** user  
**I want to** see my budget utilization  
**So that** I know how much I can still spend

**Acceptance Criteria:**
- Dashboard shows budget vs. actual spending
- Progress bars indicate percentage used
- Color coding shows status (green < 80%, yellow 80-100%, red > 100%)
- Remaining budget amount is clearly displayed
- Updates in real-time as expenses are added

**Story Points:** 5  
**Priority:** High

### US-011: Budget Alerts
**As a** user  
**I want to** receive alerts when approaching budget limits  
**So that** I can adjust my spending behavior

**Acceptance Criteria:**
- Alert shown when 80% of budget is reached
- Alert shown when 100% of budget is reached
- Alerts displayed on dashboard
- User can configure alert thresholds
- User can disable alerts for specific categories

**Story Points:** 5  
**Priority:** Medium

## Epic 4: Reports and Analytics

### US-012: Monthly Report
**As a** user  
**I want to** view a monthly spending report  
**So that** I can understand my spending patterns

**Acceptance Criteria:**
- Report shows total spending for the month
- Category breakdown with percentages
- Comparison to previous month
- Visual charts/graphs included
- Report can be exported to PDF

**Story Points:** 8  
**Priority:** High

### US-013: Spending Trends
**As a** user  
**I want to** see spending trends over time  
**So that** I can identify patterns

**Acceptance Criteria:**
- Line chart shows spending over last 6 months
- Trends shown per category
- User can change time range (3, 6, 12 months)
- Average monthly spending displayed
- Highest and lowest spending months highlighted

**Story Points:** 8  
**Priority:** Medium

### US-014: Category Analysis
**As a** user  
**I want to** analyze spending by category  
**So that** I can identify where most money goes

**Acceptance Criteria:**
- Pie chart shows category distribution
- Percentage and amount shown for each category
- Sorted by spending amount (highest first)
- User can select time period for analysis
- Top 3 categories highlighted

**Story Points:** 5  
**Priority:** Medium

### US-015: Export Data
**As a** user  
**I want to** export my financial data  
**So that** I can use it in other applications

**Acceptance Criteria:**
- User can export to CSV format
- User can export to PDF format
- Export includes all or filtered expenses
- File download starts immediately
- Exported file is properly formatted

**Story Points:** 5  
**Priority:** Medium

## Epic 5: Categories

### US-016: Create Custom Category
**As a** user  
**I want to** create custom expense categories  
**So that** I can organize expenses my way

**Acceptance Criteria:**
- User can create new category with name
- Category name must be unique
- Category color can be selected
- Category immediately available for use
- Success confirmation displayed

**Story Points:** 3  
**Priority:** Low

### US-017: Manage Categories
**As a** user  
**I want to** edit or delete custom categories  
**So that** I can keep my category list organized

**Acceptance Criteria:**
- User can rename custom categories
- User can delete custom categories
- Deleting category prompts for reassignment of existing expenses
- Predefined categories cannot be deleted
- Changes reflected immediately

**Story Points:** 5  
**Priority:** Low

## Epic 6: Receipt Management

### US-018: Attach Receipt
**As a** user  
**I want to** attach receipt images to expenses  
**So that** I can keep digital records

**Acceptance Criteria:**
- User can upload image from device
- Supported formats: JPG, PNG, PDF
- File size limit: 5MB
- Receipt thumbnail shown with expense
- Multiple receipts can be attached

**Story Points:** 5  
**Priority:** Low

### US-019: View Receipt
**As a** user  
**I want to** view attached receipts  
**So that** I can verify expense details

**Acceptance Criteria:**
- User can click to view full-size receipt
- Image displayed in modal/overlay
- Zoom and pan controls available
- Download option available
- Close button returns to expense list

**Story Points:** 3  
**Priority:** Low

## Story Prioritization

### Must Have (MVP)
- US-001, US-002, US-004, US-005, US-008, US-009, US-010, US-012

### Should Have
- US-003, US-006, US-007, US-011, US-013, US-014, US-015

### Could Have
- US-016, US-017, US-018, US-019

### Won't Have (This Release)
- Mobile app features
- Social sharing
- Investment tracking

---
**Total Story Points:** 92  
**Estimated Sprint Velocity:** 20 points per 2-week sprint  
**Estimated Duration:** 5 sprints (10 weeks)
