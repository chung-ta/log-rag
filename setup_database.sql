-- ============================================================
-- Complete Database Setup Script
-- Runs cleanup, schema creation, and data loading in sequence
-- ============================================================

\echo ''
\echo '============================================================'
\echo 'LOAN RAG DATABASE SETUP'
\echo '============================================================'
\echo ''
\echo 'This script will:'
\echo '1. Clean up existing tables and data (if any)'
\echo '2. Create database schema with tables, indexes, views'
\echo '3. Load sample test data'
\echo ''

-- Step 1: Cleanup (if tables exist)
\echo 'Step 1/3: Cleaning up existing data...'
\i cleanup.sql

-- Step 2: Create schema
\echo ''
\echo 'Step 2/3: Creating database schema...'
\i schema.sql

-- Step 3: Load data
\echo ''
\echo 'Step 3/3: Loading sample data...'
\i sample_data.sql

-- Final summary
\echo ''
\echo '============================================================'
\echo 'DATABASE SETUP COMPLETE'
\echo '============================================================'
\echo ''
\echo 'You can now:'
\echo '  - View portfolio summary: SELECT * FROM vw_portfolio_summary;'
\echo '  - View customer summaries: SELECT * FROM vw_customer_loan_summary;'
\echo '  - View payment performance: SELECT * FROM vw_payment_performance;'
\echo ''
\echo 'Table counts:'
SELECT
  'customers' as table_name,
  COUNT(*) as record_count
FROM customers
UNION ALL
SELECT
  'loans',
  COUNT(*)
FROM loans
UNION ALL
SELECT
  'payments',
  COUNT(*)
FROM payments;

\echo ''
\echo 'Loan status breakdown:'
SELECT
  loan_status,
  COUNT(*) as loan_count,
  TO_CHAR(SUM(loan_amount), '999,999,999.99') as total_amount
FROM loans
GROUP BY loan_status
ORDER BY COUNT(*) DESC;

\echo ''
\echo '============================================================'
\echo ''
