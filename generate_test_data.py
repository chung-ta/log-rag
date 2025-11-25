"""
Generate Realistic Property Test Data
======================================
Creates realistic property, neighborhood, user, and interaction data
that mimics real-world patterns for testing the Property Loan RAG system.
"""

import psycopg2
import random
from datetime import datetime, timedelta
from faker import Faker
import os
from dotenv import load_dotenv

load_dotenv()
fake = Faker()

# California cities with realistic market data
CALIFORNIA_CITIES = {
    'San Jose': {
        'median_price': 1200000,
        'price_range': (800000, 2000000),
        'school_rating': (7, 10),
        'walk_score': (60, 85),
        'crime': 'low',
        'coords': (37.3382, -121.8863)
    },
    'San Francisco': {
        'median_price': 1500000,
        'price_range': (1000000, 3000000),
        'school_rating': (6, 9),
        'walk_score': (85, 98),
        'crime': 'moderate',
        'coords': (37.7749, -122.4194)
    },
    'Palo Alto': {
        'median_price': 2800000,
        'price_range': (2000000, 5000000),
        'school_rating': (9, 10),
        'walk_score': (70, 90),
        'crime': 'very_low',
        'coords': (37.4419, -122.1430)
    },
    'Fremont': {
        'median_price': 1300000,
        'price_range': (900000, 2200000),
        'school_rating': (8, 10),
        'walk_score': (50, 70),
        'crime': 'low',
        'coords': (37.5485, -121.9886)
    },
    'Sunnyvale': {
        'median_price': 1600000,
        'price_range': (1100000, 2500000),
        'school_rating': (7, 9),
        'walk_score': (55, 75),
        'crime': 'low',
        'coords': (37.3688, -122.0363)
    },
    'Mountain View': {
        'median_price': 1800000,
        'price_range': (1300000, 2800000),
        'school_rating': (8, 10),
        'walk_score': (75, 90),
        'crime': 'very_low',
        'coords': (37.3861, -122.0839)
    },
    'Sacramento': {
        'median_price': 550000,
        'price_range': (350000, 800000),
        'school_rating': (5, 8),
        'walk_score': (40, 65),
        'crime': 'moderate',
        'coords': (38.5816, -121.4944)
    },
    'San Diego': {
        'median_price': 900000,
        'price_range': (600000, 1500000),
        'school_rating': (6, 9),
        'walk_score': (60, 80),
        'crime': 'low',
        'coords': (32.7157, -117.1611)
    },
    'Los Angeles': {
        'median_price': 950000,
        'price_range': (600000, 2000000),
        'school_rating': (5, 9),
        'walk_score': (65, 90),
        'crime': 'moderate',
        'coords': (34.0522, -118.2437)
    },
    'Irvine': {
        'median_price': 1100000,
        'price_range': (800000, 1800000),
        'school_rating': (8, 10),
        'walk_score': (55, 75),
        'crime': 'very_low',
        'coords': (33.6846, -117.8265)
    }
}

PROPERTY_TYPES = ['single-family', 'condo', 'townhouse', 'multi-family']
LOAN_STATUSES = ['active', 'paid_off', 'delinquent', 'defaulted']
CONDITIONS = ['excellent', 'good', 'fair', 'needs_work']

def connect_db():
    """Connect to loandb"""
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=os.getenv('DB_PORT', '5432'),
        database=os.getenv('DB_NAME', 'loandb'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres')
    )

def generate_street_address():
    """Generate realistic street address"""
    number = random.randint(100, 9999)
    streets = ['Oak', 'Maple', 'Cedar', 'Pine', 'Elm', 'Willow', 'Main', 'Park',
               'Washington', 'Lincoln', 'Madison', 'Jefferson', 'Adams']
    suffixes = ['Street', 'Avenue', 'Drive', 'Lane', 'Way', 'Court', 'Circle', 'Place']
    return f"{number} {random.choice(streets)} {random.choice(suffixes)}"

def generate_neighborhoods(conn, num_neighborhoods=20):
    """Generate realistic neighborhood data"""
    cursor = conn.cursor()
    neighborhoods = []

    print(f"Generating {num_neighborhoods} neighborhoods...")

    for city, data in list(CALIFORNIA_CITIES.items())[:num_neighborhoods]:
        zip_code = f"9{random.randint(4000, 4999)}"
        neighborhood_name = fake.city_suffix()

        elem_rating = round(random.uniform(*data['school_rating']), 1)
        middle_rating = round(random.uniform(*data['school_rating']), 1)
        high_rating = round(random.uniform(*data['school_rating']), 1)

        cursor.execute("""
            INSERT INTO neighborhoods (
                city, state, zip_code, neighborhood_name,
                median_household_income, population_density, average_age,
                elementary_school_name, elementary_school_rating,
                middle_school_name, middle_school_rating,
                high_school_name, high_school_rating,
                walk_score, transit_score, bike_score,
                distance_to_grocery, distance_to_hospital, distance_to_park, distance_to_restaurants,
                crime_rating, police_response_time_minutes,
                nightlife_rating, restaurant_diversity_score, outdoor_activities_score,
                median_home_price, price_trend_6_months, days_on_market_average,
                center_lat, center_lon
            ) VALUES (
                %s, 'California', %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s,
                %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s
            ) RETURNING neighborhood_id
        """, (
            city, zip_code, f"{neighborhood_name} District",
            random.randint(80000, 200000),  # median_household_income
            random.randint(2000, 8000),  # population_density
            round(random.uniform(32, 42), 1),  # average_age
            f"{neighborhood_name} Elementary", elem_rating,
            f"{neighborhood_name} Middle School", middle_rating,
            f"{city} High School", high_rating,
            random.randint(*data['walk_score']),  # walk_score
            random.randint(30, 70),  # transit_score
            random.randint(40, 80),  # bike_score
            round(random.uniform(0.3, 2.5), 2),  # distance_to_grocery
            round(random.uniform(1.0, 8.0), 2),  # distance_to_hospital
            round(random.uniform(0.2, 1.5), 2),  # distance_to_park
            round(random.uniform(0.5, 2.0), 2),  # distance_to_restaurants
            data['crime'],  # crime_rating
            random.randint(3, 12),  # police_response_time
            random.randint(3, 9) if city in ['San Francisco', 'Los Angeles'] else random.randint(2, 6),
            random.randint(5, 10),  # restaurant_diversity
            random.randint(6, 10) if 'mountain' in city.lower() else random.randint(4, 8),
            data['median_price'],
            round(random.uniform(-2.0, 5.0), 2),  # price_trend_6_months
            random.randint(15, 45),  # days_on_market_average
            data['coords'][0] + random.uniform(-0.05, 0.05),  # lat
            data['coords'][1] + random.uniform(-0.05, 0.05)   # lon
        ))

        neighborhood_id = cursor.fetchone()[0]
        neighborhoods.append((neighborhood_id, city, zip_code))
        print(f"  ✓ Created neighborhood: {city}, {neighborhood_name} District (ID: {neighborhood_id})")

    conn.commit()
    return neighborhoods

def generate_properties(conn, neighborhoods, num_properties=100):
    """Generate realistic property data"""
    cursor = conn.cursor()
    properties = []

    print(f"\nGenerating {num_properties} properties...")

    for i in range(num_properties):
        neighborhood_id, city, zip_code = random.choice(neighborhoods)
        city_data = CALIFORNIA_CITIES[city]

        # Property basics
        bedrooms = random.choices([2, 3, 4, 5, 6, 7], weights=[10, 30, 35, 15, 7, 3])[0]
        bathrooms = random.choice([2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
        square_footage = random.randint(bedrooms * 500, bedrooms * 800)
        lot_size = round(random.uniform(0.1, 0.5), 2)
        year_built = random.randint(1980, 2023)
        property_value = random.randint(*city_data['price_range'])
        property_type = random.choices(PROPERTY_TYPES, weights=[60, 20, 15, 5])[0]
        condition = random.choices(CONDITIONS, weights=[30, 45, 20, 5])[0]

        # Insert property
        cursor.execute("""
            INSERT INTO properties (
                address, city, state, zip_code, property_type,
                bedrooms, bathrooms, square_footage, lot_size, year_built,
                property_value, appraisal_date, condition, neighborhood_id
            ) VALUES (
                %s, %s, 'California', %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s
            ) RETURNING property_id
        """, (
            generate_street_address(),
            city, zip_code, property_type,
            bedrooms, bathrooms, square_footage, lot_size, year_built,
            property_value, datetime.now() - timedelta(days=random.randint(30, 365)),
            condition, neighborhood_id
        ))

        property_id = cursor.fetchone()[0]

        # Insert property features
        has_pool = random.random() < 0.3
        has_solar = random.random() < 0.4
        has_ev = random.random() < 0.25
        garage_spaces = random.choices([0, 1, 2, 3], weights=[5, 20, 60, 15])[0]
        has_backyard = property_type in ['single-family', 'townhouse']
        backyard_sqft = random.randint(500, 5000) if has_backyard else 0

        cursor.execute("""
            INSERT INTO property_features (
                property_id, has_pool, has_spa, has_fireplace, has_ac,
                has_heating, has_solar_panels, has_ev_charger,
                garage_spaces, driveway_spaces, street_parking,
                has_backyard, backyard_sqft, has_front_yard, has_patio, has_deck, fenced_yard,
                has_home_office, has_bonus_room, has_finished_basement,
                has_attic_storage, has_walk_in_closets, master_bedroom_main_floor,
                kitchen_updated, kitchen_update_year, has_granite_counters,
                has_stainless_appliances, has_island,
                includes_washer_dryer, includes_refrigerator, includes_dishwasher,
                utilities_included, average_monthly_utilities,
                has_hoa, hoa_fee_monthly, hoa_includes,
                wheelchair_accessible, single_story, wide_doorways,
                roof_year, hvac_year, water_heater_year, windows_year,
                energy_rating, insulation_quality
            ) VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s,
                %s, %s, %s,
                %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s,
                %s, %s
            )
        """, (
            property_id, has_pool, has_pool and random.random() < 0.3, random.random() < 0.6, True,
            'central', has_solar, has_ev,
            garage_spaces, random.randint(0, 2), True,
            has_backyard, backyard_sqft, has_backyard, random.random() < 0.5, random.random() < 0.4, has_backyard,
            random.random() < 0.7, random.random() < 0.4, random.random() < 0.3,
            random.random() < 0.5, bedrooms >= 3, random.random() < 0.6,
            random.random() < 0.6, random.randint(2010, 2023) if random.random() < 0.6 else None,
            random.random() < 0.7, random.random() < 0.7, random.random() < 0.6,
            True, random.random() < 0.8, True,
            ['water', 'trash'] if random.random() < 0.7 else ['trash'],
            round(random.uniform(150, 400), 2),
            property_type in ['condo', 'townhouse'],
            random.randint(100, 400) if property_type in ['condo', 'townhouse'] else 0,
            ['pool', 'gym', 'landscaping'] if property_type in ['condo', 'townhouse'] else None,
            random.random() < 0.1, random.random() < 0.3, random.random() < 0.1,
            random.randint(max(year_built, 2000), 2023),  # roof_year
            random.randint(max(year_built, 2005), 2023),  # hvac_year
            random.randint(max(year_built, 2010), 2023),  # water_heater_year
            random.randint(max(year_built, 2005), 2023),  # windows_year
            random.choice(['A+', 'A', 'B+', 'B', 'C']),
            random.choice(['excellent', 'good', 'fair'])
        ))

        properties.append(property_id)

        if (i + 1) % 20 == 0:
            print(f"  ✓ Created {i + 1} properties...")

    conn.commit()
    print(f"  ✓ Total: {num_properties} properties created")
    return properties

def generate_customers_and_loans(conn, properties):
    """Generate customers and loans for properties"""
    cursor = conn.cursor()
    print(f"\nGenerating customers and loans...")

    for i, property_id in enumerate(properties):
        # Get property value for loan calculation
        cursor.execute("SELECT property_value FROM properties WHERE property_id = %s", (property_id,))
        property_value = float(cursor.fetchone()[0])

        # Generate customer
        credit_score = random.randint(580, 850)
        annual_income = random.randint(60000, 500000)
        full_name = fake.name().split()
        first_name = full_name[0]
        last_name = full_name[-1] if len(full_name) > 1 else 'Smith'

        cursor.execute("""
            INSERT INTO customers (
                first_name, last_name, credit_score, annual_income, email, phone,
                employment_status
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s
            ) RETURNING customer_id
        """, (
            first_name,
            last_name,
            credit_score,
            annual_income,
            fake.email(),
            fake.phone_number()[:20],  # Truncate to 20 chars
            random.choice(['employed', 'self-employed'])
        ))

        customer_id = cursor.fetchone()[0]

        # Generate loan
        loan_amount = property_value * random.uniform(0.6, 0.9)  # 60-90% LTV
        interest_rate = round(random.uniform(3.5, 7.5), 4)  # 4 decimal places
        loan_term_years = random.choice([15, 20, 30])  # Years not months
        loan_status = random.choices(LOAN_STATUSES, weights=[70, 20, 7, 3])[0]
        application_date = datetime.now() - timedelta(days=random.randint(30, 1825))

        # Calculate monthly payment
        monthly_rate = interest_rate / 100 / 12
        num_payments = loan_term_years * 12
        monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)

        cursor.execute("""
            INSERT INTO loans (
                customer_id, loan_amount, interest_rate, loan_term_years,
                loan_status, application_date, property_id, monthly_payment,
                loan_type
            ) VALUES (
                %s, %s, %s, %s,
                %s, %s, %s, %s, %s
            )
        """, (
            customer_id,
            loan_amount,
            interest_rate,
            loan_term_years,
            loan_status,
            application_date,
            property_id,
            monthly_payment,
            random.choice(['conventional', 'FHA', 'VA', 'jumbo'])
        ))

    conn.commit()
    print(f"  ✓ Created {len(properties)} customers and loans")

def generate_users(conn, num_users=20):
    """Generate realistic user profiles"""
    cursor = conn.cursor()
    users = []

    print(f"\nGenerating {num_users} user profiles...")

    for i in range(num_users):
        family_size = random.choices([1, 2, 3, 4, 5, 6, 8, 10], weights=[5, 20, 15, 25, 15, 10, 7, 3])[0]
        num_adults = min(2, family_size)
        num_children = max(0, family_size - num_adults)

        credit_score = random.randint(620, 820)
        annual_income = random.randint(80000, 500000)

        # Budget based on income (typically 3-5x annual income)
        max_budget = annual_income * random.uniform(3, 5)
        min_budget = max_budget * 0.6

        # Bedrooms based on family size
        preferred_bedrooms_min = max(2, (family_size // 2))
        preferred_bedrooms_max = preferred_bedrooms_min + 2

        # Square footage based on family size
        min_square_footage = family_size * 500
        max_square_footage = family_size * 1000

        # Location preferences
        preferred_cities = random.sample(list(CALIFORNIA_CITIES.keys()), k=random.randint(2, 4))

        cursor.execute("""
            INSERT INTO users (
                email, full_name, phone, family_size, num_adults, num_children,
                children_ages, has_pets, pet_types,
                min_budget, max_budget, down_payment_available,
                preferred_bedrooms_min, preferred_bedrooms_max, preferred_bathrooms_min,
                min_square_footage, max_square_footage, preferred_cities,
                max_commute_time, priority_school_quality, priority_walkability,
                priority_outdoor_space, priority_home_office, priority_garage,
                priority_modern_kitchen, priority_energy_efficient,
                must_have_garage, must_have_yard, must_have_home_office,
                must_be_single_story, must_allow_pets,
                work_from_home, needs_guest_room,
                credit_score, annual_income, employment_status,
                move_timeline, is_first_time_buyer
            ) VALUES (
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s,
                %s, %s, %s,
                %s, %s,
                %s, %s,
                %s, %s, %s,
                %s, %s
            ) RETURNING user_id
        """, (
            fake.email(), fake.name(), fake.phone_number()[:20],
            family_size, num_adults, num_children,
            [random.randint(1, 18) for _ in range(num_children)] if num_children > 0 else None,
            random.random() < 0.4,
            ['dog'] if random.random() < 0.3 else (['cat'] if random.random() < 0.3 else None),
            min_budget, max_budget,
            max_budget * random.uniform(0.15, 0.25),  # 15-25% down payment
            preferred_bedrooms_min, preferred_bedrooms_max,
            2.0 if family_size <= 3 else 2.5,
            min_square_footage, max_square_footage,
            preferred_cities,
            random.randint(30, 60),
            random.randint(7, 10) if num_children > 0 else random.randint(3, 6),  # School priority
            random.randint(1, 10),  # walkability
            random.randint(5, 10) if family_size > 3 else random.randint(3, 8),  # outdoor space
            random.randint(7, 10) if random.random() < 0.5 else random.randint(3, 6),  # home office
            random.randint(1, 10),  # garage
            random.randint(1, 10),  # modern kitchen
            random.randint(1, 10),  # energy efficient
            random.random() < 0.7,  # must have garage
            family_size > 3,  # must have yard
            random.random() < 0.5,  # must have home office
            family_size == 1 or random.random() < 0.2,  # single story
            random.random() < 0.4,  # must allow pets
            random.random() < 0.4,  # work from home
            family_size > 4 or random.random() < 0.3,  # needs guest room
            credit_score, annual_income,
            random.choice(['employed', 'self-employed']),
            random.choice(['immediately', '1-3 months', '3-6 months', '6-12 months']),
            random.random() < 0.3  # first time buyer
        ))

        user_id = cursor.fetchone()[0]
        users.append(user_id)

        if (i + 1) % 5 == 0:
            print(f"  ✓ Created {i + 1} users...")

    conn.commit()
    print(f"  ✓ Total: {num_users} users created")
    return users

def generate_interactions(conn, users, properties, num_interactions=200):
    """Generate realistic user interactions"""
    cursor = conn.cursor()

    print(f"\nGenerating {num_interactions} user interactions...")

    interaction_types = ['view', 'save', 'share', 'dismiss', 'schedule_tour']

    for i in range(num_interactions):
        user_id = random.choice(users)
        property_id = random.choice(properties)
        interaction_type = random.choices(
            interaction_types,
            weights=[50, 20, 10, 15, 5]
        )[0]

        time_spent = random.randint(15, 300) if interaction_type == 'view' else None

        # Boolean flags for what was viewed
        viewed_photos = interaction_type == 'view' and random.random() < 0.8
        viewed_map = interaction_type == 'view' and random.random() < 0.6
        viewed_neighborhood = interaction_type == 'view' and random.random() < 0.5
        viewed_schools = interaction_type == 'view' and random.random() < 0.4
        viewed_calculator = interaction_type == 'view' and random.random() < 0.3

        user_rating = random.randint(1, 5) if interaction_type in ['save', 'schedule_tour'] else None

        dismissal_reasons = ['too_expensive', 'wrong_location', 'too_small', 'too_large', 'bad_condition', 'no_yard']
        saved_reasons = ['perfect_size', 'great_location', 'good_price', 'love_the_yard', 'excellent_schools']

        dismissal_reason = random.choice(dismissal_reasons) if interaction_type == 'dismiss' else None
        saved_reason = random.choice(saved_reasons) if interaction_type == 'save' else None

        user_notes = None
        if interaction_type == 'save':
            notes = [
                "Perfect for our family!",
                "Love the location and schools",
                "Great price for the size",
                "Needs some work but has potential",
                "Backup option if first choice falls through"
            ]
            user_notes = random.choice(notes)

        cursor.execute("""
            INSERT INTO user_interactions (
                user_id, property_id, interaction_type, interaction_timestamp,
                time_spent_seconds, viewed_photos, viewed_map,
                viewed_neighborhood_info, viewed_schools, viewed_loan_calculator,
                user_rating, user_notes, dismissal_reason, saved_reason,
                device_type, source
            ) VALUES (
                %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s,
                %s, %s
            )
        """, (
            user_id, property_id, interaction_type,
            datetime.now() - timedelta(days=random.randint(0, 90)),
            time_spent, viewed_photos, viewed_map,
            viewed_neighborhood, viewed_schools, viewed_calculator,
            user_rating, user_notes, dismissal_reason, saved_reason,
            random.choice(['mobile', 'desktop', 'tablet']),
            random.choice(['search_results', 'recommended_for_you', 'map_view', 'favorites'])
        ))

        # If saved, also add to saved_properties
        if interaction_type == 'save':
            cursor.execute("""
                INSERT INTO saved_properties (
                    user_id, property_id, user_notes, saved_reason, saved_timestamp
                ) VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT DO NOTHING
            """, (
                user_id, property_id, user_notes, saved_reason,
                datetime.now() - timedelta(days=random.randint(0, 60))
            ))

    conn.commit()
    print(f"  ✓ Created {num_interactions} interactions")

def main():
    """Generate all test data"""
    print("="*60)
    print("Property Loan RAG - Test Data Generator")
    print("="*60)

    try:
        conn = connect_db()
        print("✓ Connected to loandb\n")

        # Generate data
        neighborhoods = generate_neighborhoods(conn, num_neighborhoods=10)
        properties = generate_properties(conn, neighborhoods, num_properties=100)
        generate_customers_and_loans(conn, properties)
        users = generate_users(conn, num_users=20)
        generate_interactions(conn, users, properties, num_interactions=200)

        conn.close()

        print("\n" + "="*60)
        print("✅ SUCCESS! Test data generated:")
        print(f"   - {len(neighborhoods)} neighborhoods")
        print(f"   - {len(properties)} properties")
        print(f"   - {len(properties)} customers & loans")
        print(f"   - {len(users)} users")
        print(f"   - 200 user interactions")
        print("="*60)

        print("\n🚀 Ready to test! Try these queries:")
        print("   - 'Show me 4-bedroom homes under $1.5M'")
        print("   - 'I have a family of 8, which properties fit?'")
        print("   - 'Find properties with good schools in San Jose'")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        raise

if __name__ == "__main__":
    main()
