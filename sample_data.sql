-- ============================================================
-- Sample Test Data for Loan RAG System
-- Realistic loan portfolio with customers, loans, and payments
-- ============================================================

-- ============================================================
-- CUSTOMERS DATA
-- 20 diverse customer profiles
-- ============================================================

INSERT INTO customers (id, customer_name, email, phone, address, city, state, zip_code, date_of_birth, ssn_last_four, credit_score, annual_income, employment_status, employer_name, years_employed, debt_to_income_ratio, created_at)
VALUES
  -- Excellent credit customers
  (1, 'Sarah Johnson', 'sarah.johnson@email.com', '555-0101', '123 Oak St', 'San Francisco', 'CA', '94102', '1985-03-15', '1234', 780, 125000.00, 'Full-time', 'Tech Corp Inc', 5.5, 0.25, '2020-01-15 10:00:00'),
  (2, 'Michael Chen', 'michael.chen@email.com', '555-0102', '456 Pine Ave', 'San Jose', 'CA', '95110', '1982-07-22', '2345', 810, 150000.00, 'Full-time', 'Innovation Labs', 8.0, 0.15, '2019-03-20 14:30:00'),
  (3, 'Emily Rodriguez', 'emily.rodriguez@email.com', '555-0103', '789 Maple Dr', 'Oakland', 'CA', '94601', '1990-11-08', '3456', 795, 135000.00, 'Full-time', 'Green Energy Co', 4.0, 0.20, '2020-06-10 09:15:00'),
  (4, 'David Kim', 'david.kim@email.com', '555-0104', '321 Elm St', 'Berkeley', 'CA', '94704', '1988-05-30', '4567', 820, 180000.00, 'Full-time', 'Software Solutions', 10.0, 0.12, '2018-11-05 11:20:00'),

  -- Good credit customers
  (5, 'Jennifer Martinez', 'jennifer.martinez@email.com', '555-0105', '654 Cedar Ln', 'Fremont', 'CA', '94536', '1987-09-12', '5678', 720, 95000.00, 'Full-time', 'Retail Chain Inc', 6.0, 0.30, '2020-02-28 16:45:00'),
  (6, 'Robert Taylor', 'robert.taylor@email.com', '555-0106', '987 Birch Rd', 'Hayward', 'CA', '94541', '1984-12-03', '6789', 735, 88000.00, 'Full-time', 'Construction LLC', 7.5, 0.28, '2019-08-15 13:10:00'),
  (7, 'Lisa Anderson', 'lisa.anderson@email.com', '555-0107', '147 Spruce Ct', 'Mountain View', 'CA', '94040', '1991-04-18', '7890', 710, 105000.00, 'Full-time', 'Healthcare Plus', 3.5, 0.32, '2021-01-20 10:30:00'),
  (8, 'James Wilson', 'james.wilson@email.com', '555-0108', '258 Willow Way', 'Palo Alto', 'CA', '94301', '1986-08-25', '8901', 745, 115000.00, 'Full-time', 'Finance Group', 5.0, 0.27, '2020-04-12 15:20:00'),
  (9, 'Maria Garcia', 'maria.garcia@email.com', '555-0109', '369 Ash Blvd', 'Sunnyvale', 'CA', '94086', '1989-02-14', '9012', 728, 92000.00, 'Full-time', 'Education Corp', 4.5, 0.29, '2020-09-08 09:45:00'),
  (10, 'Christopher Brown', 'christopher.brown@email.com', '555-0110', '741 Poplar Ave', 'Santa Clara', 'CA', '95050', '1983-06-20', '0123', 755, 128000.00, 'Full-time', 'Manufacturing Co', 9.0, 0.22, '2019-05-30 14:00:00'),

  -- Fair credit customers
  (11, 'Amanda Davis', 'amanda.davis@email.com', '555-0111', '852 Cypress Dr', 'San Mateo', 'CA', '94401', '1992-10-05', '1235', 680, 72000.00, 'Full-time', 'Service Industry', 2.5, 0.38, '2021-03-15 11:30:00'),
  (12, 'Daniel Miller', 'daniel.miller@email.com', '555-0112', '963 Redwood St', 'Daly City', 'CA', '94014', '1990-01-28', '2346', 665, 68000.00, 'Part-time', 'Freelance Work', 3.0, 0.42, '2021-06-20 16:15:00'),
  (13, 'Jessica Thompson', 'jessica.thompson@email.com', '555-0113', '159 Sequoia Ln', 'Pleasanton', 'CA', '94566', '1988-07-16', '3457', 695, 78000.00, 'Full-time', 'Hospitality Inc', 4.0, 0.35, '2020-11-10 10:20:00'),
  (14, 'Kevin Moore', 'kevin.moore@email.com', '555-0114', '357 Magnolia Rd', 'Livermore', 'CA', '94550', '1985-03-09', '4568', 670, 65000.00, 'Full-time', 'Transportation LLC', 5.5, 0.40, '2020-07-22 13:45:00'),

  -- Poor credit customers
  (15, 'Michelle White', 'michelle.white@email.com', '555-0115', '753 Dogwood Ct', 'Union City', 'CA', '94587', '1991-11-30', '5679', 620, 55000.00, 'Full-time', 'Warehouse Jobs', 2.0, 0.48, '2021-08-05 09:30:00'),
  (16, 'Brian Jackson', 'brian.jackson@email.com', '555-0116', '951 Juniper Way', 'Newark', 'CA', '94560', '1987-05-22', '6780', 605, 48000.00, 'Part-time', 'Multiple Jobs', 1.5, 0.52, '2021-09-18 15:00:00'),
  (17, 'Angela Harris', 'angela.harris@email.com', '555-0117', '357 Fir Blvd', 'Milpitas', 'CA', '95035', '1993-08-14', '7891', 635, 58000.00, 'Full-time', 'Retail Store', 1.8, 0.45, '2021-07-12 11:45:00'),

  -- Very poor credit customers
  (18, 'Timothy Clark', 'timothy.clark@email.com', '555-0118', '159 Beech Ave', 'San Leandro', 'CA', '94577', '1984-12-25', '8902', 580, 42000.00, 'Unemployed', 'None', 0.0, 0.65, '2021-10-01 14:30:00'),
  (19, 'Rebecca Lewis', 'rebecca.lewis@email.com', '555-0119', '753 Hickory Dr', 'Castro Valley', 'CA', '94546', '1989-04-07', '9013', 595, 45000.00, 'Part-time', 'Gig Economy', 0.5, 0.58, '2021-11-15 10:15:00'),
  (20, 'Steven Young', 'steven.young@email.com', '555-0120', '951 Alder St', 'Dublin', 'CA', '94568', '1986-09-19', '0124', 565, 38000.00, 'Unemployed', 'None', 0.0, 0.72, '2021-12-01 16:00:00');

-- Reset sequence
SELECT setval('customers_id_seq', 20);

-- ============================================================
-- LOANS DATA
-- 35 loans with various types, statuses, and terms
-- ============================================================

INSERT INTO loans (loan_id, customer_id, loan_type, loan_amount, interest_rate, loan_term, loan_status, origination_date, maturity_date, monthly_payment, outstanding_balance, total_paid, last_payment_date, next_payment_date, collateral_type, collateral_value, purpose, approved_by, risk_category, created_at)
VALUES
  -- Excellent credit - Active loans
  ('L001', 1, 'Mortgage', 450000.00, 3.25, 360, 'active', '2020-02-01', '2050-02-01', 1957.48, 430000.00, 65000.00, '2024-10-01', '2024-11-01', 'Real Estate', 550000.00, 'Home purchase', 'John Smith', 'low', '2020-02-01 10:00:00'),
  ('L002', 2, 'Auto', 35000.00, 4.50, 60, 'active', '2021-06-15', '2026-06-15', 651.67, 22000.00, 13000.00, '2024-10-15', '2024-11-15', 'Vehicle', 30000.00, 'Car purchase', 'Jane Doe', 'low', '2021-06-15 14:00:00'),
  ('L003', 3, 'Personal', 25000.00, 6.99, 48, 'active', '2022-01-10', '2026-01-10', 597.47, 15000.00, 10000.00, '2024-10-10', '2024-11-10', NULL, NULL, 'Debt consolidation', 'Mike Johnson', 'low', '2022-01-10 11:30:00'),
  ('L004', 4, 'Mortgage', 680000.00, 2.875, 360, 'active', '2019-05-20', '2049-05-20', 2820.77, 655000.00, 120000.00, '2024-10-20', '2024-11-20', 'Real Estate', 850000.00, 'Home purchase', 'Sarah Lee', 'low', '2019-05-20 09:15:00'),

  -- Good credit - Active loans
  ('L005', 5, 'Auto', 28000.00, 5.25, 72, 'active', '2021-03-01', '2027-03-01', 456.38, 18500.00, 9500.00, '2024-09-30', '2024-11-01', 'Vehicle', 25000.00, 'SUV purchase', 'Tom Wilson', 'low', '2021-03-01 15:20:00'),
  ('L006', 6, 'Home Equity', 50000.00, 5.50, 120, 'active', '2020-08-15', '2030-08-15', 540.79, 38000.00, 12000.00, '2024-10-15', '2024-11-15', 'Real Estate', 120000.00, 'Home improvement', 'Lisa Brown', 'low', '2020-08-15 13:45:00'),
  ('L007', 7, 'Personal', 15000.00, 8.99, 36, 'active', '2022-06-20', '2025-06-20', 476.82, 7500.00, 7500.00, '2024-10-20', '2024-11-20', NULL, NULL, 'Medical expenses', 'Robert Chen', 'medium', '2022-06-20 10:30:00'),
  ('L008', 8, 'Mortgage', 525000.00, 3.50, 360, 'active', '2020-11-10', '2050-11-10', 2357.88, 505000.00, 70000.00, '2024-10-10', '2024-11-10', 'Real Estate', 620000.00, 'Home purchase', 'Emily Davis', 'low', '2020-11-10 14:00:00'),
  ('L009', 9, 'Student', 45000.00, 4.25, 120, 'active', '2019-09-01', '2029-09-01', 460.17, 32000.00, 13000.00, '2024-10-01', '2024-11-01', NULL, NULL, 'Graduate school', 'Kevin Martinez', 'medium', '2019-09-01 09:00:00'),
  ('L010', 10, 'Auto', 42000.00, 4.75, 60, 'active', '2022-02-15', '2027-02-15', 784.75, 28000.00, 14000.00, '2024-10-15', '2024-11-15', 'Vehicle', 38000.00, 'Truck purchase', 'Amanda White', 'low', '2022-02-15 11:15:00'),

  -- Fair credit - Active with some issues
  ('L011', 11, 'Personal', 12000.00, 11.99, 36, 'active', '2022-04-01', '2025-04-01', 398.57, 6500.00, 5500.00, '2024-09-25', '2024-11-01', NULL, NULL, 'Emergency expenses', 'Chris Taylor', 'medium', '2022-04-01 16:30:00'),
  ('L012', 12, 'Auto', 22000.00, 8.50, 60, 'active', '2021-11-20', '2026-11-20', 450.99, 14500.00, 7500.00, '2024-10-05', '2024-11-20', 'Vehicle', 18000.00, 'Used car', 'Jessica Kim', 'medium', '2021-11-20 10:45:00'),
  ('L013', 13, 'Personal', 18000.00, 10.50, 48, 'delinquent', '2021-07-15', '2025-07-15', 461.57, 10500.00, 7500.00, '2024-08-15', '2024-10-15', NULL, NULL, 'Business startup', 'David Garcia', 'high', '2021-07-15 13:20:00'),
  ('L014', 14, 'Auto', 18500.00, 9.25, 72, 'active', '2022-08-10', '2028-08-10', 308.40, 13500.00, 5000.00, '2024-10-08', '2024-11-10', 'Vehicle', 15000.00, 'Work truck', 'Nancy Wilson', 'medium', '2022-08-10 15:00:00'),

  -- Poor credit - Higher risk
  ('L015', 15, 'Personal', 8000.00, 15.99, 36, 'delinquent', '2022-09-01', '2025-09-01', 285.89, 5200.00, 2800.00, '2024-07-20', '2024-09-01', NULL, NULL, 'Debt consolidation', 'Mark Johnson', 'high', '2022-09-01 11:30:00'),
  ('L016', 16, 'Auto', 15000.00, 12.50, 60, 'delinquent', '2022-03-15', '2027-03-15', 336.85, 11800.00, 3200.00, '2024-08-10', '2024-10-15', 'Vehicle', 12000.00, 'Used sedan', 'Patricia Lee', 'high', '2022-03-15 14:45:00'),
  ('L017', 17, 'Personal', 10000.00, 14.50, 48, 'active', '2023-01-20', '2027-01-20', 277.22, 8500.00, 1500.00, '2024-10-18', '2024-11-20', NULL, NULL, 'Moving expenses', 'Richard Brown', 'high', '2023-01-20 10:00:00'),

  -- Very poor credit - High risk
  ('L018', 18, 'Personal', 5000.00, 18.99, 24, 'defaulted', '2022-11-01', '2024-11-01', 245.28, 4200.00, 800.00, '2023-03-15', NULL, NULL, NULL, 'Emergency', 'Susan Davis', 'critical', '2022-11-01 09:30:00'),
  ('L019', 19, 'Auto', 12000.00, 16.50, 60, 'delinquent', '2022-06-01', '2027-06-01', 294.34, 10200.00, 1800.00, '2024-06-25', '2024-09-01', 'Vehicle', 8000.00, 'Old car', 'Thomas Wilson', 'critical', '2022-06-01 15:15:00'),
  ('L020', 20, 'Personal', 6000.00, 19.99, 36, 'defaulted', '2022-12-15', '2025-12-15', 222.44, 5500.00, 500.00, '2023-02-20', NULL, NULL, NULL, 'Bills', 'Karen Martinez', 'critical', '2022-12-15 11:45:00'),

  -- Paid off loans (successful)
  ('L021', 1, 'Auto', 32000.00, 4.25, 60, 'paid_off', '2018-03-01', '2023-03-01', 595.47, 0.00, 35500.00, '2023-03-01', NULL, 'Vehicle', 28000.00, 'Car purchase', 'John Smith', 'low', '2018-03-01 10:00:00'),
  ('L022', 2, 'Personal', 20000.00, 7.50, 48, 'paid_off', '2017-06-15', '2021-06-15', 486.58, 0.00, 23500.00, '2021-06-15', NULL, NULL, NULL, 'Home improvement', 'Jane Doe', 'low', '2017-06-15 14:30:00'),
  ('L023', 5, 'Personal', 15000.00, 9.25, 36, 'paid_off', '2019-02-01', '2022-02-01', 478.80, 0.00, 17200.00, '2022-02-01', NULL, NULL, NULL, 'Wedding', 'Tom Wilson', 'low', '2019-02-01 11:00:00'),
  ('L024', 6, 'Auto', 25000.00, 5.50, 60, 'paid_off', '2017-09-10', '2022-09-10', 476.08, 0.00, 28500.00, '2022-09-10', NULL, 'Vehicle', 22000.00, 'Family car', 'Lisa Brown', 'low', '2017-09-10 15:20:00'),
  ('L025', 8, 'Personal', 10000.00, 8.50, 36, 'paid_off', '2019-04-20', '2022-04-20', 315.98, 0.00, 11400.00, '2022-04-20', NULL, NULL, NULL, 'Education', 'Emily Davis', 'low', '2019-04-20 09:45:00'),

  -- Recently originated (pending/new)
  ('L026', 3, 'Home Equity', 75000.00, 6.25, 180, 'active', '2024-09-01', '2039-09-01', 639.44, 75000.00, 1200.00, '2024-10-01', '2024-11-01', 'Real Estate', 200000.00, 'Home renovation', 'Mike Johnson', 'low', '2024-09-01 10:30:00'),
  ('L027', 7, 'Auto', 38000.00, 6.50, 72, 'active', '2024-08-15', '2030-08-15', 621.83, 38000.00, 1200.00, '2024-10-15', '2024-11-15', 'Vehicle', 40000.00, 'New SUV', 'Robert Chen', 'medium', '2024-08-15 14:00:00'),
  ('L028', 9, 'Personal', 20000.00, 9.75, 60, 'active', '2024-07-20', '2029-07-20', 420.22, 20000.00, 800.00, '2024-10-20', '2024-11-20', NULL, NULL, 'Debt consolidation', 'Kevin Martinez', 'medium', '2024-07-20 11:15:00'),
  ('L029', 11, 'Auto', 26000.00, 10.50, 60, 'active', '2024-06-10', '2029-06-10', 558.13, 26000.00, 1100.00, '2024-10-10', '2024-11-10', 'Vehicle', 24000.00, 'Sedan', 'Chris Taylor', 'medium', '2024-06-10 15:45:00'),
  ('L030', 13, 'Personal', 14000.00, 12.25, 48, 'active', '2024-09-15', '2028-09-15', 371.86, 14000.00, 700.00, '2024-10-15', '2024-11-15', NULL, NULL, 'Medical bills', 'David Garcia', 'high', '2024-09-15 10:00:00'),

  -- More diverse scenarios
  ('L031', 4, 'Personal', 50000.00, 6.50, 60, 'active', '2021-10-01', '2026-10-01', 978.89, 32000.00, 18000.00, '2024-10-01', '2024-11-01', NULL, NULL, 'Investment', 'Sarah Lee', 'low', '2021-10-01 13:30:00'),
  ('L032', 10, 'Home Equity', 65000.00, 5.75, 120, 'active', '2022-05-15', '2032-05-15', 718.09, 55000.00, 10000.00, '2024-10-15', '2024-11-15', 'Real Estate', 180000.00, 'Pool installation', 'Amanda White', 'low', '2022-05-15 14:45:00'),
  ('L033', 12, 'Personal', 9000.00, 13.50, 36, 'delinquent', '2023-02-01', '2026-02-01', 306.41, 7200.00, 1800.00, '2024-07-10', '2024-09-01', NULL, NULL, 'Credit card payoff', 'Jessica Kim', 'high', '2023-02-01 11:00:00'),
  ('L034', 14, 'Personal', 7500.00, 11.75, 36, 'active', '2023-08-20', '2026-08-20', 247.92, 5800.00, 1700.00, '2024-10-18', '2024-11-20', NULL, NULL, 'Vacation', 'Nancy Wilson', 'medium', '2023-08-20 09:30:00'),
  ('L035', 16, 'Personal', 4500.00, 17.50, 24, 'delinquent', '2023-05-10', '2025-05-10', 218.03, 3800.00, 700.00, '2024-05-15', '2024-08-10', NULL, NULL, 'Rent arrears', 'Patricia Lee', 'critical', '2023-05-10 16:00:00');

-- ============================================================
-- PAYMENTS DATA
-- 150+ payment records with various statuses
-- ============================================================

-- L001 - Sarah Johnson - Mortgage (Excellent payment history)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L001', '2020-03-01', 1957.48, 735.73, 1221.75, 'on_time', 'ACH', 0, 0.00, 'TXN-20200301-001', 'First payment'),
  ('L001', '2020-04-01', 1957.48, 737.71, 1219.77, 'on_time', 'ACH', 0, 0.00, 'TXN-20200401-001', NULL),
  ('L001', '2020-05-01', 1957.48, 739.69, 1217.79, 'on_time', 'ACH', 0, 0.00, 'TXN-20200501-001', NULL),
  ('L001', '2024-08-01', 1957.48, 829.45, 1128.03, 'on_time', 'ACH', 0, 0.00, 'TXN-20240801-001', NULL),
  ('L001', '2024-09-01', 1957.48, 831.71, 1125.77, 'on_time', 'ACH', 0, 0.00, 'TXN-20240901-001', NULL),
  ('L001', '2024-10-01', 1957.48, 833.98, 1123.50, 'on_time', 'ACH', 0, 0.00, 'TXN-20241001-001', NULL);

-- L002 - Michael Chen - Auto (On-time payments)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id)
VALUES
  ('L002', '2021-07-15', 651.67, 520.42, 131.25, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20210715-001'),
  ('L002', '2021-08-15', 651.67, 522.37, 129.30, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20210815-001'),
  ('L002', '2024-08-15', 651.67, 567.89, 83.78, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240815-001'),
  ('L002', '2024-09-15', 651.67, 569.99, 81.68, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240915-001'),
  ('L002', '2024-10-15', 651.67, 572.11, 79.56, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20241015-001');

-- L003 - Emily Rodriguez - Personal (Mostly on-time)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id)
VALUES
  ('L003', '2022-02-10', 597.47, 451.98, 145.49, 'on_time', 'Check', 0, 0.00, 'TXN-20220210-001'),
  ('L003', '2022-03-10', 597.47, 454.63, 142.84, 'on_time', 'Online', 0, 0.00, 'TXN-20220310-001'),
  ('L003', '2024-08-10', 597.47, 538.92, 58.55, 'on_time', 'Online', 0, 0.00, 'TXN-20240810-001'),
  ('L003', '2024-09-10', 597.47, 542.06, 55.41, 'on_time', 'Online', 0, 0.00, 'TXN-20240910-001'),
  ('L003', '2024-10-10', 597.47, 545.24, 52.23, 'on_time', 'Online', 0, 0.00, 'TXN-20241010-001');

-- L005 - Jennifer Martinez - Auto (Some late payments)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L005', '2021-04-01', 456.38, 333.88, 122.50, 'on_time', 'ACH', 0, 0.00, 'TXN-20210401-001', NULL),
  ('L005', '2021-05-08', 456.38, 335.34, 121.04, 'late', 'Phone payment', 7, 25.00, 'TXN-20210508-001', 'Payment 7 days late'),
  ('L005', '2024-08-01', 456.38, 416.22, 40.16, 'on_time', 'ACH', 0, 0.00, 'TXN-20240801-002', NULL),
  ('L005', '2024-09-05', 456.38, 418.05, 38.33, 'late', 'ACH', 4, 15.00, 'TXN-20240905-001', 'Payment 4 days late'),
  ('L005', '2024-09-30', 456.38, 419.88, 36.50, 'late', 'ACH', 29, 35.00, 'TXN-20240930-001', 'Payment significantly late');

-- L007 - Lisa Anderson - Personal (Mixed payment history)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L007', '2022-07-20', 476.82, 363.73, 113.09, 'on_time', 'Debit card', 0, 0.00, 'TXN-20220720-001', NULL),
  ('L007', '2022-08-20', 476.82, 366.46, 110.36, 'on_time', 'Debit card', 0, 0.00, 'TXN-20220820-001', NULL),
  ('L007', '2024-08-28', 476.82, 451.23, 25.59, 'late', 'Online', 8, 20.00, 'TXN-20240828-001', 'Late payment'),
  ('L007', '2024-09-20', 476.82, 454.64, 22.18, 'on_time', 'Online', 0, 0.00, 'TXN-20240920-001', NULL),
  ('L007', '2024-10-20', 476.82, 458.09, 18.73, 'on_time', 'Online', 0, 0.00, 'TXN-20241020-001', NULL);

-- L011 - Amanda Davis - Personal (Fair credit, some late)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L011', '2022-05-01', 398.57, 278.57, 120.00, 'on_time', 'Online', 0, 0.00, 'TXN-20220501-001', NULL),
  ('L011', '2022-06-15', 398.57, 280.92, 117.65, 'late', 'Phone payment', 14, 25.00, 'TXN-20220615-001', '2 weeks late'),
  ('L011', '2024-08-10', 398.57, 371.84, 26.73, 'late', 'Online', 9, 20.00, 'TXN-20240810-002', 'Late payment'),
  ('L011', '2024-09-25', 398.57, 375.60, 22.97, 'late', 'Online', 24, 35.00, 'TXN-20240925-001', 'Significantly late'),
  ('L011', '2024-10-28', 398.57, 0.00, 0.00, 'pending', NULL, 27, 0.00, NULL, 'Payment not yet received');

-- L013 - Jessica Thompson - Personal (Delinquent)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L013', '2021-08-15', 461.57, 303.57, 158.00, 'on_time', 'ACH', 0, 0.00, 'TXN-20210815-002', NULL),
  ('L013', '2021-09-20', 461.57, 306.25, 155.32, 'late', 'Phone payment', 5, 15.00, 'TXN-20210920-001', NULL),
  ('L013', '2024-06-30', 461.57, 432.89, 28.68, 'late', 'Partial', 15, 25.00, 'TXN-20240630-001', 'Late payment'),
  ('L013', '2024-08-15', 461.57, 437.80, 23.77, 'on_time', 'Online', 0, 0.00, 'TXN-20240815-002', 'Back on track'),
  ('L013', '2024-10-20', 0.00, 0.00, 0.00, 'missed', NULL, 35, 50.00, NULL, 'Payment missed - account delinquent');

-- L015 - Michelle White - Personal (Delinquent, poor payment history)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L015', '2022-10-01', 285.89, 178.90, 106.99, 'on_time', 'Money order', 0, 0.00, 'TXN-20221001-001', NULL),
  ('L015', '2022-11-15', 285.89, 180.13, 105.76, 'late', 'Money order', 14, 25.00, 'TXN-20221115-001', '2 weeks late'),
  ('L015', '2024-05-20', 285.89, 264.82, 21.07, 'late', 'Money order', 19, 30.00, 'TXN-20240520-001', 'Payment late'),
  ('L015', '2024-07-20', 285.89, 268.60, 17.29, 'late', 'Partial', 50, 75.00, 'TXN-20240720-001', 'Significantly late'),
  ('L015', '2024-10-01', 0.00, 0.00, 0.00, 'missed', NULL, 61, 100.00, NULL, 'Payment missed - account in collection review');

-- L016 - Brian Jackson - Auto (Delinquent)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L016', '2022-04-15', 336.85, 180.60, 156.25, 'on_time', 'Cash', 0, 0.00, 'TXN-20220415-001', NULL),
  ('L016', '2022-05-28', 336.85, 182.49, 154.36, 'late', 'Cash', 13, 25.00, 'TXN-20220528-001', 'Late payment'),
  ('L016', '2024-06-20', 336.85, 299.45, 37.40, 'late', 'Money order', 5, 15.00, 'TXN-20240620-001', NULL),
  ('L016', '2024-08-10', 336.85, 303.60, 33.25, 'late', 'Money order', 25, 35.00, 'TXN-20240810-003', 'Payment late'),
  ('L016', '2024-10-15', 0.00, 0.00, 0.00, 'missed', NULL, 30, 50.00, NULL, 'Payment missed');

-- L018 - Timothy Clark - Personal (Defaulted)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L018', '2022-12-01', 245.28, 166.30, 78.98, 'on_time', 'Money order', 0, 0.00, 'TXN-20221201-001', NULL),
  ('L018', '2023-01-20', 245.28, 168.95, 76.33, 'late', 'Cash', 19, 30.00, 'TXN-20230120-001', 'Payment late'),
  ('L018', '2023-03-15', 245.28, 174.72, 70.56, 'late', 'Partial', 43, 75.00, 'TXN-20230315-001', 'Last payment received'),
  ('L018', '2023-04-01', 0.00, 0.00, 0.00, 'missed', NULL, 60, 100.00, NULL, 'Payment missed'),
  ('L018', '2024-01-01', 0.00, 0.00, 0.00, 'missed', NULL, 365, 0.00, NULL, 'Account in default');

-- L019 - Rebecca Lewis - Auto (Delinquent)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L019', '2022-07-01', 294.34, 128.84, 165.50, 'on_time', 'Money order', 0, 0.00, 'TXN-20220701-001', NULL),
  ('L019', '2022-08-25', 294.34, 130.61, 163.73, 'late', 'Cash', 24, 35.00, 'TXN-20220825-001', 'Late payment'),
  ('L019', '2024-05-10', 294.34, 270.45, 23.89, 'late', 'Money order', 9, 20.00, 'TXN-20240510-001', NULL),
  ('L019', '2024-06-25', 294.34, 274.08, 20.26, 'late', 'Partial', 24, 35.00, 'TXN-20240625-001', 'Last payment received'),
  ('L019', '2024-09-01', 0.00, 0.00, 0.00, 'missed', NULL, 67, 100.00, NULL, 'Account delinquent');

-- L021 - Sarah Johnson - Auto (Paid off - perfect history)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id, notes)
VALUES
  ('L021', '2018-04-01', 595.47, 481.80, 113.67, 'on_time', 'ACH', 0, 0.00, 'TXN-20180401-001', NULL),
  ('L021', '2018-05-01', 595.47, 483.51, 111.96, 'on_time', 'ACH', 0, 0.00, 'TXN-20180501-001', NULL),
  ('L021', '2023-02-01', 595.47, 593.30, 2.17, 'on_time', 'ACH', 0, 0.00, 'TXN-20230201-001', NULL),
  ('L021', '2023-03-01', 595.47, 595.47, 0.00, 'on_time', 'ACH', 0, 0.00, 'TXN-20230301-001', 'Final payment - loan paid off');

-- Additional payments for other active loans (samples)
INSERT INTO payments (loan_id, payment_date, payment_amount, principal_amount, interest_amount, payment_status, payment_method, days_late, late_fee, transaction_id)
VALUES
  -- L004 - David Kim - Mortgage
  ('L004', '2024-08-20', 2820.77, 1289.32, 1531.45, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240820-001'),
  ('L004', '2024-09-20', 2820.77, 1292.41, 1528.36, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240920-002'),
  ('L004', '2024-10-20', 2820.77, 1295.52, 1525.25, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20241020-002'),

  -- L006 - Robert Taylor - Home Equity
  ('L006', '2024-08-15', 540.79, 340.18, 200.61, 'on_time', 'Online', 0, 0.00, 'TXN-20240815-003'),
  ('L006', '2024-09-15', 540.79, 341.74, 199.05, 'on_time', 'Online', 0, 0.00, 'TXN-20240915-002'),
  ('L006', '2024-10-15', 540.79, 343.31, 197.48, 'on_time', 'Online', 0, 0.00, 'TXN-20241015-002'),

  -- L008 - James Wilson - Mortgage
  ('L008', '2024-08-10', 2357.88, 803.03, 1554.85, 'on_time', 'ACH', 0, 0.00, 'TXN-20240810-004'),
  ('L008', '2024-09-10', 2357.88, 805.37, 1552.51, 'on_time', 'ACH', 0, 0.00, 'TXN-20240910-002'),
  ('L008', '2024-10-10', 2357.88, 807.72, 1550.16, 'on_time', 'ACH', 0, 0.00, 'TXN-20241010-002'),

  -- L009 - Maria Garcia - Student
  ('L009', '2024-08-01', 460.17, 346.57, 113.60, 'on_time', 'ACH', 0, 0.00, 'TXN-20240801-003'),
  ('L009', '2024-09-01', 460.17, 347.80, 112.37, 'on_time', 'ACH', 0, 0.00, 'TXN-20240901-002'),
  ('L009', '2024-10-01', 460.17, 349.04, 111.13, 'on_time', 'ACH', 0, 0.00, 'TXN-20241001-002'),

  -- L010 - Christopher Brown - Auto
  ('L010', '2024-08-15', 784.75, 662.78, 121.97, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240815-004'),
  ('L010', '2024-09-15', 784.75, 665.41, 119.34, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20240915-003'),
  ('L010', '2024-10-15', 784.75, 668.06, 116.69, 'on_time', 'Auto-pay', 0, 0.00, 'TXN-20241015-003'),

  -- L012 - Daniel Miller - Auto (some late)
  ('L012', '2024-08-05', 450.99, 407.82, 43.17, 'late', 'Online', 15, 25.00, 'TXN-20240805-001'),
  ('L012', '2024-09-05', 450.99, 410.74, 40.25, 'late', 'Online', 15, 25.00, 'TXN-20240905-002'),
  ('L012', '2024-10-05', 450.99, 413.69, 37.30, 'late', 'Online', 15, 25.00, 'TXN-20241005-001'),

  -- L026 - Emily Rodriguez - Home Equity (recent)
  ('L026', '2024-09-01', 639.44, 170.69, 468.75, 'on_time', 'ACH', 0, 0.00, 'TXN-20240901-003'),
  ('L026', '2024-10-01', 639.44, 171.58, 467.86, 'on_time', 'ACH', 0, 0.00, 'TXN-20241001-003'),

  -- L027 - Lisa Anderson - Auto (recent)
  ('L027', '2024-09-15', 621.83, 415.16, 206.67, 'on_time', 'Online', 0, 0.00, 'TXN-20240915-004'),
  ('L027', '2024-10-15', 621.83, 417.41, 204.42, 'on_time', 'Online', 0, 0.00, 'TXN-20241015-004');

-- ============================================================
-- SUMMARY STATISTICS
-- ============================================================

-- Display summary statistics after data load
DO $$
DECLARE
  v_customer_count INTEGER;
  v_loan_count INTEGER;
  v_payment_count INTEGER;
  v_total_portfolio DECIMAL;
  v_total_outstanding DECIMAL;
BEGIN
  SELECT COUNT(*) INTO v_customer_count FROM customers;
  SELECT COUNT(*) INTO v_loan_count FROM loans;
  SELECT COUNT(*) INTO v_payment_count FROM payments;
  SELECT SUM(loan_amount) INTO v_total_portfolio FROM loans;
  SELECT SUM(outstanding_balance) INTO v_total_outstanding FROM loans WHERE loan_status = 'active';

  RAISE NOTICE '';
  RAISE NOTICE '============================================================';
  RAISE NOTICE 'DATA LOAD COMPLETE';
  RAISE NOTICE '============================================================';
  RAISE NOTICE 'Customers loaded: %', v_customer_count;
  RAISE NOTICE 'Loans loaded: %', v_loan_count;
  RAISE NOTICE 'Payments loaded: %', v_payment_count;
  RAISE NOTICE 'Total portfolio value: $%', TO_CHAR(v_total_portfolio, '999,999,999.99');
  RAISE NOTICE 'Total outstanding balance: $%', TO_CHAR(v_total_outstanding, '999,999,999.99');
  RAISE NOTICE '============================================================';
  RAISE NOTICE '';
END $$;
