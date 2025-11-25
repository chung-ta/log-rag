-- ============================================================
-- Database Cleanup Script
-- Removes all data and objects for fresh start
-- ============================================================

-- ============================================================
-- WARNING: This script will delete ALL data
-- Use with caution
-- ============================================================

BEGIN;

-- Display warning
DO $$
BEGIN
  RAISE NOTICE '';
  RAISE NOTICE '============================================================';
  RAISE NOTICE 'WARNING: About to drop all tables and data';
  RAISE NOTICE '============================================================';
  RAISE NOTICE '';
END $$;

-- Drop all triggers
DROP TRIGGER IF EXISTS trg_update_loan_balance ON payments;
DROP TRIGGER IF EXISTS trg_customers_updated_at ON customers;
DROP TRIGGER IF EXISTS trg_loans_updated_at ON loans;

-- Drop all functions
DROP FUNCTION IF EXISTS calculate_risk_score(INTEGER, DECIMAL, DECIMAL, INTEGER);
DROP FUNCTION IF EXISTS update_loan_balance();
DROP FUNCTION IF EXISTS update_modified_column();

-- Drop all views
DROP VIEW IF EXISTS vw_portfolio_summary;
DROP VIEW IF EXISTS vw_customer_loan_summary;
DROP VIEW IF EXISTS vw_payment_performance;

-- Drop all tables (cascade handles foreign keys)
DROP TABLE IF EXISTS payments CASCADE;
DROP TABLE IF EXISTS loans CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

-- Display completion message
DO $$
BEGIN
  RAISE NOTICE '';
  RAISE NOTICE '============================================================';
  RAISE NOTICE 'CLEANUP COMPLETE';
  RAISE NOTICE 'All tables, views, functions, and triggers removed';
  RAISE NOTICE '============================================================';
  RAISE NOTICE '';
END $$;

COMMIT;
