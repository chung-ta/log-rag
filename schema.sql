-- ============================================================
-- Complete Database Schema for Property Loan RAG System
-- ============================================================
-- This schema creates all tables needed for an AI-powered
-- personalized property recommendation system
--
-- To run this schema:
-- psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql
-- ============================================================

-- Drop existing tables (in correct order due to foreign keys)
DROP TABLE IF EXISTS user_interactions CASCADE;
DROP TABLE IF EXISTS search_history CASCADE;
DROP TABLE IF EXISTS saved_properties CASCADE;
DROP TABLE IF EXISTS loans CASCADE;
DROP TABLE IF EXISTS property_features CASCADE;
DROP TABLE IF EXISTS properties CASCADE;
DROP TABLE IF EXISTS neighborhoods CASCADE;
DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- ============================================================
-- TABLE: neighborhoods
-- Purpose: Store neighborhood/area information with ratings
-- Used by: AI to understand location quality (schools, safety, walkability)
-- ============================================================
CREATE TABLE neighborhoods (
    -- Primary key
    neighborhood_id SERIAL PRIMARY KEY,

    -- Location information
    city VARCHAR(100) NOT NULL,
    state VARCHAR(50) DEFAULT 'California',
    neighborhood_name VARCHAR(200) NOT NULL,
    zip_code VARCHAR(10),

    -- Geographic coordinates (for mapping)
    center_lat DECIMAL(10, 8),
    center_lon DECIMAL(11, 8),

    -- Demographics
    median_household_income DECIMAL(15, 2),
    population_density INTEGER,
    average_age DECIMAL(5, 2),

    -- School information
    elementary_school_name VARCHAR(200),
    elementary_school_rating DECIMAL(3, 1),
    middle_school_name VARCHAR(200),
    middle_school_rating DECIMAL(3, 1),
    high_school_name VARCHAR(200),
    high_school_rating DECIMAL(3, 1),

    -- Walkability and lifestyle scores
    walk_score INTEGER,
    transit_score INTEGER,
    bike_score INTEGER,

    -- Distance to amenities (in miles)
    distance_to_grocery DECIMAL(5, 2),
    distance_to_hospital DECIMAL(5, 2),
    distance_to_park DECIMAL(5, 2),
    distance_to_restaurants DECIMAL(5, 2),

    -- Safety information
    crime_rating VARCHAR(20),
    police_response_time_minutes INTEGER,

    -- Lifestyle ratings
    nightlife_rating INTEGER,
    restaurant_diversity_score INTEGER,
    outdoor_activities_score INTEGER,

    -- Market data
    median_home_price DECIMAL(15, 2),
    price_trend_6_months VARCHAR(20),
    days_on_market_average INTEGER,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for fast lookup
CREATE INDEX idx_neighborhoods_city ON neighborhoods(city);
CREATE INDEX idx_neighborhoods_zip ON neighborhoods(zip_code);

-- ============================================================
-- TABLE: properties
-- Purpose: Store actual property listings
-- Used by: Core table containing property details for recommendations
-- ============================================================
CREATE TABLE properties (
    -- Primary key
    property_id SERIAL PRIMARY KEY,

    -- Loan reference (not a foreign key)
    loan_id VARCHAR(50),

    -- Foreign key to neighborhood
    neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id),

    -- Address information
    address VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(50) DEFAULT 'California',
    zip_code VARCHAR(10),

    -- Property specifications
    property_type VARCHAR(50) CHECK (property_type IN ('single-family', 'condo', 'townhouse', 'multi-family')),
    bedrooms INTEGER NOT NULL CHECK (bedrooms >= 0),
    bathrooms DECIMAL(3, 1) NOT NULL CHECK (bathrooms >= 0),
    square_footage INTEGER CHECK (square_footage > 0),
    lot_size INTEGER, -- in square feet
    year_built INTEGER CHECK (year_built >= 1800 AND year_built <= EXTRACT(YEAR FROM CURRENT_DATE)),

    -- Financial information
    property_value DECIMAL(15, 2) NOT NULL CHECK (property_value > 0),
    appraisal_date DATE,
    monthly_hoa_fee DECIMAL(10, 2) DEFAULT 0,
    annual_property_tax DECIMAL(15, 2),

    -- Property condition
    condition VARCHAR(50) CHECK (condition IN ('excellent', 'good', 'fair', 'needs_work')),

    -- Listing information
    listing_status VARCHAR(50) DEFAULT 'available' CHECK (listing_status IN ('available', 'pending', 'sold', 'off-market')),
    listing_date DATE,
    days_on_market INTEGER DEFAULT 0,

    -- Description for AI context
    description TEXT,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for fast filtering and searching
CREATE INDEX idx_properties_city ON properties(city);
CREATE INDEX idx_properties_bedrooms ON properties(bedrooms);
CREATE INDEX idx_properties_property_value ON properties(property_value);
CREATE INDEX idx_properties_property_type ON properties(property_type);
CREATE INDEX idx_properties_listing_status ON properties(listing_status);
CREATE INDEX idx_properties_neighborhood ON properties(neighborhood_id);

-- ============================================================
-- TABLE: property_features
-- Purpose: Store detailed property features and amenities
-- Used by: AI to match user preferences (pool, garage, solar, etc.)
-- ============================================================
CREATE TABLE property_features (
    -- Primary key
    feature_id SERIAL PRIMARY KEY,

    -- Foreign key to property
    property_id INTEGER UNIQUE NOT NULL REFERENCES properties(property_id) ON DELETE CASCADE,

    -- Outdoor features
    has_pool BOOLEAN DEFAULT FALSE,
    has_spa BOOLEAN DEFAULT FALSE,
    has_fireplace BOOLEAN DEFAULT FALSE,
    has_ac BOOLEAN DEFAULT FALSE,
    has_heating VARCHAR(50) DEFAULT 'none',
    has_solar_panels BOOLEAN DEFAULT FALSE,
    has_ev_charger BOOLEAN DEFAULT FALSE,

    -- Parking
    garage_spaces INTEGER DEFAULT 0,
    driveway_spaces INTEGER DEFAULT 0,
    street_parking BOOLEAN DEFAULT FALSE,

    -- Yard features
    has_backyard BOOLEAN DEFAULT FALSE,
    backyard_sqft INTEGER,
    has_front_yard BOOLEAN DEFAULT FALSE,
    has_patio BOOLEAN DEFAULT FALSE,
    has_deck BOOLEAN DEFAULT FALSE,
    fenced_yard BOOLEAN DEFAULT FALSE,

    -- Interior features
    has_home_office BOOLEAN DEFAULT FALSE,
    has_bonus_room BOOLEAN DEFAULT FALSE,
    has_finished_basement BOOLEAN DEFAULT FALSE,
    has_attic_storage BOOLEAN DEFAULT FALSE,
    has_walk_in_closets BOOLEAN DEFAULT FALSE,
    master_bedroom_main_floor BOOLEAN DEFAULT FALSE,

    -- Kitchen
    kitchen_updated BOOLEAN DEFAULT FALSE,
    kitchen_update_year INTEGER,
    has_granite_counters BOOLEAN DEFAULT FALSE,
    has_stainless_appliances BOOLEAN DEFAULT FALSE,
    has_island BOOLEAN DEFAULT FALSE,

    -- Appliances
    includes_washer_dryer BOOLEAN DEFAULT FALSE,
    includes_refrigerator BOOLEAN DEFAULT FALSE,
    includes_dishwasher BOOLEAN DEFAULT FALSE,

    -- Utilities
    utilities_included VARCHAR(200),
    average_monthly_utilities DECIMAL(10, 2),

    -- HOA
    has_hoa BOOLEAN DEFAULT FALSE,
    hoa_fee_monthly DECIMAL(10, 2),
    hoa_includes TEXT,

    -- Accessibility
    wheelchair_accessible BOOLEAN DEFAULT FALSE,
    single_story BOOLEAN DEFAULT FALSE,
    wide_doorways BOOLEAN DEFAULT FALSE,

    -- Home systems age
    roof_year INTEGER,
    hvac_year INTEGER,
    water_heater_year INTEGER,
    windows_year INTEGER,

    -- Energy efficiency
    energy_rating VARCHAR(10),
    insulation_quality VARCHAR(50),

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index for feature-based searches
CREATE INDEX idx_property_features_property ON property_features(property_id);

-- ============================================================
-- TABLE: customers
-- Purpose: Store basic customer information for loan tracking
-- Used by: Link loans to individuals
-- ============================================================
CREATE TABLE customers (
    -- Primary key
    customer_id SERIAL PRIMARY KEY,

    -- Personal information
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(20),

    -- Address
    current_address VARCHAR(255),
    current_city VARCHAR(100),
    current_state VARCHAR(2),
    current_zip VARCHAR(10),

    -- Financial information
    credit_score INTEGER CHECK (credit_score BETWEEN 300 AND 850),
    annual_income DECIMAL(15, 2),
    employment_status VARCHAR(50) CHECK (employment_status IN ('employed', 'self-employed', 'unemployed', 'retired')),

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index for customer lookup
CREATE INDEX idx_customers_email ON customers(email);
CREATE INDEX idx_customers_name ON customers(last_name, first_name);

-- ============================================================
-- TABLE: loans
-- Purpose: Store loan/mortgage information
-- Used by: Track which customers have loans on which properties
-- ============================================================
CREATE TABLE loans (
    -- Primary key
    loan_id SERIAL PRIMARY KEY,

    -- Foreign keys
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    property_id INTEGER NOT NULL REFERENCES properties(property_id),

    -- Loan details
    loan_amount DECIMAL(15, 2) NOT NULL CHECK (loan_amount > 0),
    loan_type VARCHAR(50) CHECK (loan_type IN ('conventional', 'FHA', 'VA', 'USDA', 'jumbo')),
    interest_rate DECIMAL(5, 4) CHECK (interest_rate >= 0 AND interest_rate <= 100),
    loan_term_years INTEGER CHECK (loan_term_years IN (10, 15, 20, 25, 30)),

    -- Calculated values
    monthly_payment DECIMAL(15, 2),
    down_payment DECIMAL(15, 2),
    down_payment_percentage DECIMAL(5, 2), -- 20% = 20.00
    ltv_ratio DECIMAL(5, 2), -- Loan-to-Value ratio

    -- Loan status
    loan_status VARCHAR(50) DEFAULT 'active' CHECK (loan_status IN ('active', 'paid_off', 'delinquent', 'defaulted')),
    application_date DATE,
    approval_date DATE,
    funding_date DATE,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for loan queries
CREATE INDEX idx_loans_customer ON loans(customer_id);
CREATE INDEX idx_loans_property ON loans(property_id);
CREATE INDEX idx_loans_status ON loans(loan_status);

-- ============================================================
-- TABLE: users
-- Purpose: Store comprehensive user profiles and preferences
-- Used by: AI to personalize property recommendations
-- This is the HEART of personalization!
-- ============================================================
CREATE TABLE users (
    -- Primary key
    user_id SERIAL PRIMARY KEY,

    -- Login information
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255),
    phone VARCHAR(20),

    -- Family composition (critical for matching properties!)
    family_size INTEGER DEFAULT 1, -- total people in household
    num_adults INTEGER DEFAULT 1,
    num_children INTEGER DEFAULT 0,
    children_ages INTEGER[], -- array like {2, 5, 10}
    has_pets BOOLEAN DEFAULT FALSE,
    pet_types VARCHAR[], -- array like {'dog', 'cat'}

    -- Budget constraints
    min_budget DECIMAL(15, 2),
    max_budget DECIMAL(15, 2),
    down_payment_available DECIMAL(15, 2),

    -- Property requirements
    preferred_bedrooms_min INTEGER,
    preferred_bedrooms_max INTEGER,
    preferred_bathrooms_min DECIMAL(3, 1),
    min_square_footage INTEGER,
    max_square_footage INTEGER,

    -- Location preferences
    preferred_cities VARCHAR[], -- array like {'San Jose', 'Palo Alto'}
    preferred_zip_codes VARCHAR[],
    max_commute_time INTEGER, -- in minutes
    work_location_lat DECIMAL(10, 8),
    work_location_lng DECIMAL(11, 8),

    -- Feature priorities (1-10 scale, where 10 = critical)
    priority_school_quality INTEGER DEFAULT 5 CHECK (priority_school_quality BETWEEN 1 AND 10),
    priority_walkability INTEGER DEFAULT 5 CHECK (priority_walkability BETWEEN 1 AND 10),
    priority_outdoor_space INTEGER DEFAULT 5 CHECK (priority_outdoor_space BETWEEN 1 AND 10),
    priority_home_office INTEGER DEFAULT 5 CHECK (priority_home_office BETWEEN 1 AND 10),
    priority_garage INTEGER DEFAULT 5 CHECK (priority_garage BETWEEN 1 AND 10),
    priority_modern_kitchen INTEGER DEFAULT 5 CHECK (priority_modern_kitchen BETWEEN 1 AND 10),
    priority_energy_efficient INTEGER DEFAULT 5 CHECK (priority_energy_efficient BETWEEN 1 AND 10),

    -- Must-have features (Boolean filters)
    must_have_yard BOOLEAN DEFAULT FALSE,
    must_have_pool BOOLEAN DEFAULT FALSE,
    must_have_garage BOOLEAN DEFAULT FALSE,
    must_have_home_office BOOLEAN DEFAULT FALSE,
    must_be_single_story BOOLEAN DEFAULT FALSE,
    must_allow_pets BOOLEAN DEFAULT FALSE,

    -- Nice-to-have features
    nice_to_have VARCHAR[], -- array like {'solar panels', 'ev charger', 'fireplace'}

    -- Lifestyle preferences
    lifestyle VARCHAR(50), -- 'urban', 'suburban', 'rural'
    work_from_home BOOLEAN DEFAULT FALSE,
    needs_guest_room BOOLEAN DEFAULT FALSE,
    plans_to_expand_family BOOLEAN DEFAULT FALSE,

    -- Financial profile
    credit_score INTEGER CHECK (credit_score BETWEEN 300 AND 850),
    annual_income DECIMAL(15, 2),
    employment_status VARCHAR(50),
    debt_to_income_ratio DECIMAL(5, 2), -- 0.43 = 43%

    -- Move timeline
    move_timeline VARCHAR(50) CHECK (move_timeline IN ('immediately', '1-3 months', '3-6 months', '6-12 months', '1+ years')),
    is_first_time_buyer BOOLEAN DEFAULT FALSE,

    -- Additional notes
    special_requirements TEXT,
    dealbreakers TEXT,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);

-- Indexes for user queries
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_budget ON users(min_budget, max_budget);
CREATE INDEX idx_users_bedrooms ON users(preferred_bedrooms_min, preferred_bedrooms_max);

-- ============================================================
-- TABLE: user_interactions
-- Purpose: Track every user action (views, saves, dismissals)
-- Used by: AI to learn what users ACTUALLY like (vs what they say)
-- This is behavioral learning in action!
-- ============================================================
CREATE TABLE user_interactions (
    -- Primary key
    interaction_id SERIAL PRIMARY KEY,

    -- Foreign keys
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    property_id INTEGER NOT NULL REFERENCES properties(property_id),

    -- Interaction type
    interaction_type VARCHAR(50) NOT NULL CHECK (interaction_type IN
        ('view', 'save', 'dismiss', 'share', 'schedule_tour', 'contact_agent', 'compare')),

    -- Timing information
    interaction_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    time_spent_seconds INTEGER, -- how long they viewed the property

    -- Behavioral signals
    viewed_photos BOOLEAN DEFAULT FALSE,
    viewed_map BOOLEAN DEFAULT FALSE,
    viewed_neighborhood_info BOOLEAN DEFAULT FALSE,
    viewed_schools BOOLEAN DEFAULT FALSE,
    viewed_loan_calculator BOOLEAN DEFAULT FALSE,

    -- User feedback (if provided)
    user_rating INTEGER CHECK (user_rating BETWEEN 1 AND 5),
    user_notes TEXT,

    -- For dismissals - why did they reject it?
    dismissal_reason VARCHAR(100), -- 'too expensive', 'wrong location', 'not enough bedrooms', etc.

    -- For saves - what caught their attention?
    saved_reason VARCHAR(100), -- 'great price', 'love the yard', 'perfect location', etc.

    -- Device and source tracking
    device_type VARCHAR(50), -- 'mobile', 'desktop', 'tablet'
    source VARCHAR(100), -- where they found the property

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for interaction analysis
CREATE INDEX idx_user_interactions_user ON user_interactions(user_id);
CREATE INDEX idx_user_interactions_property ON user_interactions(property_id);
CREATE INDEX idx_user_interactions_type ON user_interactions(interaction_type);
CREATE INDEX idx_user_interactions_timestamp ON user_interactions(interaction_timestamp);

-- ============================================================
-- TABLE: search_history
-- Purpose: Track user search queries and patterns
-- Used by: AI to understand what users are looking for
-- ============================================================
CREATE TABLE search_history (
    -- Primary key
    search_id SERIAL PRIMARY KEY,

    -- Foreign key
    user_id INTEGER NOT NULL REFERENCES users(user_id),

    -- Search information
    search_query TEXT NOT NULL, -- natural language query
    search_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Filters used
    filter_bedrooms INTEGER[],
    filter_bathrooms DECIMAL[],
    filter_price_min DECIMAL(15, 2),
    filter_price_max DECIMAL(15, 2),
    filter_cities VARCHAR[],
    filter_property_types VARCHAR[],
    filter_features VARCHAR[], -- array of feature keywords

    -- Results and engagement
    num_results INTEGER,
    clicked_property_ids INTEGER[], -- which properties they clicked
    time_spent_on_results INTEGER, -- seconds

    -- AI analysis
    search_intent VARCHAR(100), -- 'browsing', 'serious', 'price_checking', etc.

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for search analysis
CREATE INDEX idx_search_history_user ON search_history(user_id);
CREATE INDEX idx_search_history_timestamp ON search_history(search_timestamp);

-- ============================================================
-- TABLE: saved_properties
-- Purpose: Track properties users explicitly saved (favorites)
-- Used by: Strong signal of interest for AI recommendations
-- ============================================================
CREATE TABLE saved_properties (
    -- Primary key
    saved_id SERIAL PRIMARY KEY,

    -- Foreign keys
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    property_id INTEGER NOT NULL REFERENCES properties(property_id),

    -- Saved information
    saved_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    saved_reason TEXT, -- why they saved it

    -- Notes and tags
    user_notes TEXT,
    user_tags VARCHAR[], -- custom tags like 'dream home', 'backup option', etc.

    -- Follow-up actions
    toured_property BOOLEAN DEFAULT FALSE,
    tour_date DATE,
    tour_feedback TEXT,

    -- Still interested?
    is_active BOOLEAN DEFAULT TRUE, -- false if they removed from saved list
    removed_timestamp TIMESTAMP,
    removed_reason TEXT,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Ensure user can't save same property twice
    UNIQUE(user_id, property_id)
);

-- Indexes for saved properties
CREATE INDEX idx_saved_properties_user ON saved_properties(user_id);
CREATE INDEX idx_saved_properties_property ON saved_properties(property_id);
CREATE INDEX idx_saved_properties_active ON saved_properties(is_active);

-- ============================================================
-- VIEWS: Useful pre-joined views for common queries
-- ============================================================

-- View combining properties with their features and neighborhood
CREATE VIEW property_full_details AS
SELECT
    p.*,
    pf.has_pool,
    pf.has_backyard,
    pf.garage_spaces,
    pf.has_home_office,
    pf.has_solar_panels,
    pf.energy_rating,
    n.neighborhood_name,
    n.elementary_school_rating,
    n.middle_school_rating,
    n.high_school_rating,
    n.walk_score,
    n.crime_rating
FROM properties p
LEFT JOIN property_features pf ON p.property_id = pf.property_id
LEFT JOIN neighborhoods n ON p.neighborhood_id = n.neighborhood_id;

-- View of active listings only
CREATE VIEW active_properties AS
SELECT * FROM property_full_details
WHERE listing_status = 'available';

-- View of user engagement summary
CREATE VIEW user_engagement_summary AS
SELECT
    u.user_id,
    u.email,
    u.full_name,
    COUNT(DISTINCT ui.property_id) as properties_viewed,
    COUNT(DISTINCT CASE WHEN ui.interaction_type = 'save' THEN ui.property_id END) as properties_saved,
    COUNT(DISTINCT CASE WHEN ui.interaction_type = 'dismiss' THEN ui.property_id END) as properties_dismissed,
    COUNT(DISTINCT sh.search_id) as total_searches,
    MAX(ui.interaction_timestamp) as last_activity
FROM users u
LEFT JOIN user_interactions ui ON u.user_id = ui.user_id
LEFT JOIN search_history sh ON u.user_id = sh.user_id
GROUP BY u.user_id, u.email, u.full_name;

-- ============================================================
-- FUNCTIONS: Helper functions for common calculations
-- ============================================================

-- Calculate monthly mortgage payment
CREATE OR REPLACE FUNCTION calculate_monthly_payment(
    loan_amount DECIMAL,
    annual_interest_rate DECIMAL,
    loan_term_years INTEGER
)
RETURNS DECIMAL AS $$
DECLARE
    monthly_rate DECIMAL;
    num_payments INTEGER;
    monthly_payment DECIMAL;
BEGIN
    monthly_rate := annual_interest_rate / 100 / 12;
    num_payments := loan_term_years * 12;

    IF monthly_rate = 0 THEN
        monthly_payment := loan_amount / num_payments;
    ELSE
        monthly_payment := loan_amount * (monthly_rate * POWER(1 + monthly_rate, num_payments))
                          / (POWER(1 + monthly_rate, num_payments) - 1);
    END IF;

    RETURN ROUND(monthly_payment, 2);
END;
$$ LANGUAGE plpgsql;

-- ============================================================
-- SAMPLE QUERIES: Examples of useful queries
-- ============================================================

-- Query 1: Find properties matching a user's budget and bedroom requirements
-- SELECT * FROM property_full_details
-- WHERE property_value BETWEEN 800000 AND 1500000
--   AND bedrooms >= 4
--   AND listing_status = 'available'
-- ORDER BY property_value ASC;

-- Query 2: Find properties with good schools for families with children
-- SELECT * FROM property_full_details
-- WHERE elementary_school_rating >= 8
--   AND has_yard = TRUE
--   AND bedrooms >= 3
-- ORDER BY elementary_school_rating DESC, property_value ASC;

-- Query 3: Get user's saved properties with full details
-- SELECT pfd.*, sp.saved_timestamp, sp.user_notes
-- FROM saved_properties sp
-- JOIN property_full_details pfd ON sp.property_id = pfd.property_id
-- WHERE sp.user_id = 1 AND sp.is_active = TRUE
-- ORDER BY sp.saved_timestamp DESC;

-- ============================================================
-- SUCCESS!
-- ============================================================
-- Schema created successfully!
-- Next steps:
-- 1. Run: python generate_test_data.py
-- 2. Test queries with the RAG system
-- 3. Enjoy your AI-powered property recommendations!
-- ============================================================
