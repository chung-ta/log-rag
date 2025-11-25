# Loan RAG Database - Sample Tables and Test Data

This directory contains SQL scripts to set up a complete loan portfolio database for testing the LLM RAG (Retrieval Augmented Generation) system.

## Overview

The database models a realistic loan portfolio with:
- **20 customers** with diverse credit profiles (excellent to very poor)
- **35 loans** of various types (mortgage, auto, personal, home equity, student)
- **150+ payments** with various statuses (on-time, late, missed, defaulted)

## Files

| File | Description |
|------|-------------|
| `schema.sql` | Complete DDL: tables, indexes, views, functions, triggers |
| `sample_data.sql` | Realistic test data with diverse scenarios |
| `cleanup.sql` | Drops all tables and objects for fresh start |
| `setup_database.sql` | All-in-one script (runs all three in sequence) |
| `DATABASE_README.md` | This documentation file |

## Database Schema

### Tables

#### 1. customers
Stores customer demographic and financial information.

**Key Fields:**
- `id` - Primary key
- `customer_name`, `email`, `phone` - Contact info
- `credit_score` - FICO score (300-850)
- `annual_income` - Yearly income
- `employment_status` - Employment type
- `debt_to_income_ratio` - DTI ratio

**Indexes:**
- Credit score, email, customer name

#### 2. loans
Stores loan account information.

**Key Fields:**
- `loan_id` - Primary key (varchar format: L001, L002...)
- `customer_id` - Foreign key to customers
- `loan_type` - Mortgage, Auto, Personal, Home Equity, Student
- `loan_amount` - Principal amount
- `interest_rate` - Annual percentage rate
- `loan_term` - Term in months
- `loan_status` - active, paid_off, defaulted, delinquent, pending
- `outstanding_balance` - Current balance owed
- `risk_category` - low, medium, high, critical

**Indexes:**
- Customer ID, status, type, origination date, risk category

#### 3. payments
Stores payment transaction history.

**Key Fields:**
- `payment_id` - Primary key (auto-increment)
- `loan_id` - Foreign key to loans
- `payment_date` - Date payment received
- `payment_amount` - Total payment
- `principal_amount` - Principal portion
- `interest_amount` - Interest portion
- `payment_status` - on_time, late, missed, partial, pending
- `days_late` - Days past due date
- `late_fee` - Late fee charged

**Indexes:**
- Loan ID, status, payment date, transaction ID

### Views

#### vw_portfolio_summary
Aggregated portfolio statistics by loan status:
- Loan count
- Total loan amount
- Total outstanding balance
- Total collected
- Average interest rate
- Average credit score

#### vw_customer_loan_summary
Customer-level summary with:
- Total loans per customer
- Total borrowed
- Total outstanding
- Active vs defaulted loan counts

#### vw_payment_performance
Payment history analysis:
- Total payments
- On-time payment count and percentage
- Late payment count
- Missed payment count
- Total late fees

### Functions

#### calculate_risk_score()
Calculates risk score (0-100) based on:
- Credit score (30 points max)
- Debt-to-income ratio (40 points max)
- Late payment history (30 points max)

#### update_loan_balance()
Trigger function that automatically updates loan balance when payment is received.

## Quick Start

### Option 1: All-in-One Setup (Recommended)

```bash
# Connect to your database and run the complete setup
psql -h localhost -p 5443 -U postgres -d postgres -f setup_database.sql
```

This single command will:
1. Clean up any existing tables
2. Create the schema
3. Load sample data
4. Display summary statistics

### Option 2: Step-by-Step Setup

If you prefer to run steps individually:

```bash
# 1. Create schema
psql -h localhost -p 5443 -U postgres -d postgres -f schema.sql

# 2. Load data
psql -h localhost -p 5443 -U postgres -d postgres -f sample_data.sql

# 3. (Optional) Clean up when needed
psql -h localhost -p 5443 -U postgres -d postgres -f cleanup.sql
```

### Using Docker Container (atlantisdb)

If you're using the atlantisdb container from your setup:

```bash
# Method 1: Copy file into container and execute
docker cp setup_database.sql atlantisdb:/tmp/
docker exec -it atlantisdb psql -U postgres -d postgres -f /tmp/setup_database.sql

# Method 2: Pipe directly from host
docker exec -i atlantisdb psql -U postgres -d postgres < setup_database.sql
```

## Sample Data Details

### Customer Distribution

| Credit Category | Credit Score Range | Count |
|----------------|-------------------|-------|
| Excellent | 780-850 | 4 |
| Good | 710-755 | 6 |
| Fair | 665-695 | 4 |
| Poor | 605-635 | 3 |
| Very Poor | 565-595 | 3 |

### Loan Type Distribution

| Loan Type | Count | Typical Amount |
|-----------|-------|----------------|
| Mortgage | 5 | $450K-$680K |
| Auto | 12 | $15K-$42K |
| Personal | 13 | $4.5K-$50K |
| Home Equity | 3 | $50K-$75K |
| Student | 1 | $45K |

### Loan Status Distribution

| Status | Count | Description |
|--------|-------|-------------|
| Active | 22 | Current, making payments |
| Paid Off | 5 | Successfully completed |
| Delinquent | 6 | Behind on payments |
| Defaulted | 2 | In default status |

### Payment Scenarios Included

1. **Perfect payment history** (L001, L002, L021)
   - Always on-time
   - No late fees
   - Auto-pay setup

2. **Occasional late payments** (L005, L007)
   - Mostly on-time
   - 1-2 late payments per year
   - Small late fees

3. **Consistently late** (L011, L012)
   - Regularly 5-15 days late
   - Accumulating late fees
   - Still making payments

4. **Delinquent accounts** (L013, L015, L016)
   - 30+ days past due
   - Missed payments
   - High late fees
   - At risk of default

5. **Defaulted accounts** (L018, L020)
   - No payments in 90+ days
   - Account in collections
   - Significant balance remaining

## Useful Queries

### Portfolio Overview

```sql
-- Overall portfolio summary
SELECT * FROM vw_portfolio_summary;

-- Total portfolio value
SELECT
  COUNT(*) as total_loans,
  TO_CHAR(SUM(loan_amount), '$999,999,999.99') as total_value,
  TO_CHAR(SUM(outstanding_balance), '$999,999,999.99') as outstanding,
  TO_CHAR(SUM(total_paid), '$999,999,999.99') as collected
FROM loans;
```

### Risk Analysis

```sql
-- High-risk loans
SELECT
  l.loan_id,
  c.customer_name,
  c.credit_score,
  l.loan_amount,
  l.outstanding_balance,
  l.loan_status,
  l.risk_category
FROM loans l
JOIN customers c ON l.customer_id = c.id
WHERE l.risk_category IN ('high', 'critical')
OR l.loan_status IN ('defaulted', 'delinquent')
ORDER BY l.outstanding_balance DESC;
```

### Payment Performance

```sql
-- Customers with payment issues
SELECT
  c.customer_name,
  c.credit_score,
  COUNT(CASE WHEN p.payment_status = 'late' THEN 1 END) as late_payments,
  COUNT(CASE WHEN p.payment_status = 'missed' THEN 1 END) as missed_payments,
  SUM(p.late_fee) as total_late_fees
FROM customers c
JOIN loans l ON c.id = l.customer_id
JOIN payments p ON l.loan_id = p.loan_id
GROUP BY c.customer_name, c.credit_score
HAVING COUNT(CASE WHEN p.payment_status IN ('late', 'missed') THEN 1 END) > 0
ORDER BY missed_payments DESC, late_payments DESC;
```

### Loan Details

```sql
-- Complete loan details with customer info
SELECT
  l.loan_id,
  c.customer_name,
  c.credit_score,
  l.loan_type,
  TO_CHAR(l.loan_amount, '$999,999.99') as loan_amount,
  l.interest_rate || '%' as rate,
  l.loan_term || ' months' as term,
  l.loan_status,
  TO_CHAR(l.outstanding_balance, '$999,999.99') as outstanding,
  l.origination_date,
  l.next_payment_date
FROM loans l
JOIN customers c ON l.customer_id = c.id
WHERE l.loan_status = 'active'
ORDER BY l.outstanding_balance DESC;
```

### Delinquency Report

```sql
-- Loans with recent missed payments
SELECT
  l.loan_id,
  c.customer_name,
  l.loan_amount,
  l.outstanding_balance,
  l.next_payment_date,
  COUNT(p.payment_id) as total_payments,
  COUNT(CASE WHEN p.payment_status = 'missed' THEN 1 END) as missed_count,
  MAX(p.payment_date) as last_payment_date,
  CURRENT_DATE - MAX(p.payment_date) as days_since_last_payment
FROM loans l
JOIN customers c ON l.customer_id = c.id
LEFT JOIN payments p ON l.loan_id = p.loan_id
WHERE l.loan_status IN ('delinquent', 'defaulted')
GROUP BY l.loan_id, c.customer_name, l.loan_amount, l.outstanding_balance, l.next_payment_date
ORDER BY days_since_last_payment DESC;
```

## Testing RAG Queries

Once the data is loaded, you can test your LLM RAG system with questions like:

### Basic Queries
- "How many total loans are in the portfolio?"
- "What is the total outstanding balance?"
- "What is the average credit score of our customers?"

### Analysis Queries
- "Which customers have the highest risk loans?"
- "Show me all delinquent loans"
- "What is the default rate?"
- "Which loan types have the highest interest rates?"

### Customer-Specific
- "What loans does Sarah Johnson have?"
- "Show me payment history for loan L001"
- "Which customers have perfect payment history?"

### Risk Assessment
- "How many high-risk loans are there?"
- "What is the total exposure to defaulted loans?"
- "Which customers have credit scores below 650?"

### Payment Analysis
- "What is the on-time payment rate?"
- "How much has been collected in late fees?"
- "Which loans have the most missed payments?"

## Data Maintenance

### Resetting the Database

To start fresh:

```bash
psql -h localhost -p 5443 -U postgres -d postgres -f cleanup.sql
psql -h localhost -p 5443 -U postgres -d postgres -f schema.sql
psql -h localhost -p 5443 -U postgres -d postgres -f sample_data.sql
```

Or use the all-in-one script:

```bash
psql -h localhost -p 5443 -U postgres -d postgres -f setup_database.sql
```

### Adding More Data

To add additional test data, you can:

1. Insert manually using SQL
2. Modify `sample_data.sql` and reload
3. Use the database functions to maintain data integrity

**Example - Adding a new customer and loan:**

```sql
-- Add customer
INSERT INTO customers (customer_name, email, credit_score, annual_income, employment_status)
VALUES ('John Doe', 'john.doe@email.com', 750, 85000, 'Full-time');

-- Add loan (using the customer ID from above)
INSERT INTO loans (loan_id, customer_id, loan_type, loan_amount, interest_rate, loan_term,
                   loan_status, origination_date, maturity_date, monthly_payment,
                   outstanding_balance, risk_category)
VALUES ('L036', LASTVAL(), 'Auto', 30000, 5.5, 60, 'active',
        CURRENT_DATE, CURRENT_DATE + INTERVAL '60 months', 575.00,
        30000, 'low');
```

## Database Triggers

The database includes automatic triggers:

### update_loan_balance
Automatically updates loan balance when payment is recorded:
```sql
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount,
                      interest_amount, payment_status, payment_method)
VALUES ('L001', CURRENT_DATE, 1957.48, 833.98, 1123.50, 'on_time', 'ACH');

-- Loan outstanding_balance, total_paid, and last_payment_date
-- are automatically updated by trigger
```

### Timestamp Management
Automatically updates `updated_at` timestamp on customers and loans tables when records are modified.

## Schema Validation

After loading data, verify the setup:

```sql
-- Check table counts
SELECT
  'customers' as table_name, COUNT(*) as count FROM customers
UNION ALL SELECT 'loans', COUNT(*) FROM loans
UNION ALL SELECT 'payments', COUNT(*) FROM payments;

-- Verify foreign key relationships
SELECT
  l.loan_id,
  l.customer_id,
  c.customer_name,
  COUNT(p.payment_id) as payment_count
FROM loans l
JOIN customers c ON l.customer_id = c.id
LEFT JOIN payments p ON l.loan_id = p.loan_id
GROUP BY l.loan_id, l.customer_id, c.customer_name
ORDER BY payment_count DESC
LIMIT 5;

-- Test views
SELECT * FROM vw_portfolio_summary;
SELECT * FROM vw_customer_loan_summary LIMIT 5;
SELECT * FROM vw_payment_performance LIMIT 5;

-- Test function
SELECT calculate_risk_score(650, 25000, 50000, 2) as risk_score;
```

## Troubleshooting

### Connection Issues

```bash
# Verify container is running
docker ps | grep atlantisdb

# Check container logs
docker logs atlantisdb

# Test connection
psql -h localhost -p 5443 -U postgres -d postgres -c "SELECT version();"
```

### Permission Issues

If you get permission errors:

```sql
-- Grant necessary permissions
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO postgres;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO postgres;
```

### Foreign Key Errors

If you get foreign key constraint violations, ensure you're loading data in the correct order:
1. Customers (no dependencies)
2. Loans (depends on customers)
3. Payments (depends on loans)

The provided scripts handle this automatically.

## Integration with RAG System

This database is designed to work with the LLM RAG system described in `COMPLETE_LLM_RAG_GUIDE.md`:

1. **Data Ingestion**: The RAG system will query this database to extract loan data
2. **Document Creation**: Each loan record becomes a rich document with customer and payment context
3. **Vector Embeddings**: Documents are converted to embeddings for similarity search
4. **Natural Language Queries**: Users can ask questions about the portfolio in plain English

### Connection Configuration

Update your `.env` file:

```bash
DB_HOST=localhost
DB_PORT=5443
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=postgres
```

## Next Steps

1. ✅ Load the database using `setup_database.sql`
2. ✅ Verify data with sample queries
3. ✅ Configure your RAG system connection (see COMPLETE_LLM_RAG_GUIDE.md)
4. ✅ Run the data ingestion pipeline
5. ✅ Test natural language queries

## License

This sample database is provided for testing and educational purposes.

## Support

For issues or questions:
- Review the COMPLETE_LLM_RAG_GUIDE.md for RAG system setup
- Check PostgreSQL documentation for database questions
- Verify your Docker container is running properly
