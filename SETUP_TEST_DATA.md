# Setup Test Data for Property Loan RAG System

This guide shows how to populate your `loandb` database with realistic test data for development and testing.

## 📋 What Gets Generated

The `generate_test_data.py` script creates:

| Data Type | Count | Description |
|-----------|-------|-------------|
| **Neighborhoods** | 10 | Real California cities with schools, crime data, walkability scores |
| **Properties** | 100 | Diverse properties (2-7 bedrooms, $350K-$5M) |
| **Property Features** | 100 | Detailed amenities (pool, garage, solar, etc.) |
| **Customers & Loans** | 100 | Realistic loan data linked to properties |
| **User Profiles** | 20 | Varied family sizes, budgets, preferences |
| **User Interactions** | 200 | Views, saves, dismissals, tours |

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd /Users/chungta/development/workspace/experiment/loan-rag

# Install data generation dependencies
pip install -r requirements_data.txt
```

### Step 2: Configure Database

Create or update your `.env` file:

```bash
# Create .env file if it doesn't exist
cat > .env << EOF
DB_HOST=localhost
DB_PORT=5470
DB_NAME=loandb
DB_USER=postgres
DB_PASSWORD=your_password

OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
EOF
```

### Step 3: Run Data Generator

```bash
python generate_test_data.py
```

**Expected output:**
```
============================================================
Property Loan RAG - Test Data Generator
============================================================
✓ Connected to loandb

Generating 10 neighborhoods...
  ✓ Created neighborhood: San Jose, Willow Glen District (ID: 1)
  ✓ Created neighborhood: San Francisco, Marina District (ID: 2)
  ...

Generating 100 properties...
  ✓ Created 20 properties...
  ✓ Created 40 properties...
  ...
  ✓ Total: 100 properties created

Generating customers and loans...
  ✓ Created 100 customers and loans

Generating 20 user profiles...
  ✓ Created 5 users...
  ✓ Created 10 users...
  ✓ Total: 20 users created

Generating 200 user interactions...
  ✓ Created 200 interactions

============================================================
✅ SUCCESS! Test data generated:
   - 10 neighborhoods
   - 100 properties
   - 100 customers & loans
   - 20 users
   - 200 user interactions
============================================================

🚀 Ready to test! Try these queries:
   - 'Show me 4-bedroom homes under $1.5M'
   - 'I have a family of 8, which properties fit?'
   - 'Find properties with good schools in San Jose'
```

## 📊 Sample Data Details

### Cities Included
- San Jose
- San Francisco
- Palo Alto
- Fremont
- Sunnyvale
- Mountain View
- Sacramento
- San Diego
- Los Angeles
- Irvine

### Property Types Distribution
- **Single-family**: 60%
- **Condo**: 20%
- **Townhouse**: 15%
- **Multi-family**: 5%

### Price Ranges by City
| City | Price Range |
|------|-------------|
| Palo Alto | $2M - $5M |
| San Francisco | $1M - $3M |
| Mountain View | $1.3M - $2.8M |
| San Jose | $800K - $2M |
| Sacramento | $350K - $800K |

### User Profiles Include
- Single professionals
- Couples
- Small families (3-4 people)
- Medium families (5-6 people)
- Large families (8-10 people)
- Varied budgets ($240K - $2.5M)
- Different priorities (schools, walkability, outdoor space)

### Interaction Types
- Property views (50%)
- Saved properties (20%)
- Dismissed properties (15%)
- Shared properties (10%)
- Scheduled tours (5%)

## 🧪 Testing the Data

### 1. Verify Data in Database

```bash
# Connect to database
psql -h localhost -p 5470 -U postgres -d loandb

# Check record counts
SELECT
    (SELECT COUNT(*) FROM neighborhoods) as neighborhoods,
    (SELECT COUNT(*) FROM properties) as properties,
    (SELECT COUNT(*) FROM property_features) as features,
    (SELECT COUNT(*) FROM users) as users,
    (SELECT COUNT(*) FROM user_interactions) as interactions,
    (SELECT COUNT(*) FROM loans) as loans;
```

### 2. Test with Python

```python
from generate_test_data import connect_db
import pandas as pd

conn = connect_db()

# Get a sample of properties
df = pd.read_sql("""
    SELECT p.address, p.city, p.bedrooms, p.property_value,
           n.elementary_school_rating
    FROM properties p
    JOIN neighborhoods n ON p.neighborhood_id = n.neighborhood_id
    LIMIT 10
""", conn)

print(df)
conn.close()
```

### 3. Test with RAG System

```python
from loan_rag_setup import PersonalizedPropertyRAG

rag = PersonalizedPropertyRAG()

# Test query for user_id 1
result = rag.query_with_personalization(
    user_id=1,
    natural_query="Show me properties that fit my family"
)

print(result['answer'])
```

## 🔄 Regenerating Data

To start fresh:

```bash
# Option 1: Drop and recreate (WARNING: Deletes all data!)
psql -h localhost -p 5470 -U postgres -d loandb < schema.sql

# Option 2: Just regenerate (adds more data)
python generate_test_data.py
```

## 🎯 Example Queries to Test

Once data is loaded, try these natural language queries:

### For Different User Profiles

**Large Family (User ID 1-5):**
```python
rag.query_with_personalization(1, "I have 8 kids. Which properties have enough space?")
```

**Budget Conscious (User ID 6-10):**
```python
rag.query_with_personalization(6, "Show me affordable homes under $800K")
```

**School Priority (User ID 11-15):**
```python
rag.query_with_personalization(11, "Find homes near excellent schools")
```

**First Time Buyer (User ID 16-20):**
```python
rag.query_with_personalization(16, "What can I afford with $120K income?")
```

### General Queries

- "Compare properties in San Jose vs Fremont"
- "Show me homes with pools and big yards"
- "What's available in Palo Alto for under $2.5M?"
- "Find single-family homes with home offices"
- "Which properties are best for work-from-home?"

## 📝 Data Characteristics

### Realistic Market Patterns
✅ Prices correlate with location (Palo Alto > SF > San Jose)
✅ Newer homes have higher energy ratings
✅ Larger homes have more bathrooms
✅ Condos typically have HOAs
✅ School ratings affect neighborhood desirability
✅ User behavior is realistic (more views than saves)

### Property Features
✅ 30% have pools (weighted by price)
✅ 40% have solar panels
✅ 70% have garages (1-3 spaces)
✅ 60% have updated kitchens
✅ Single-family homes have yards
✅ Condos have HOA fees

### User Behavior
✅ Users with children prioritize schools
✅ Larger families need more bedrooms
✅ Budget constraints are respected
✅ Users dismiss properties for specific reasons
✅ Saved properties get higher ratings
✅ Interaction history is chronological

## 🛠 Customization

### Generate More/Less Data

Edit `generate_test_data.py`:

```python
# In main() function, change these numbers:
neighborhoods = generate_neighborhoods(conn, num_neighborhoods=20)  # Default: 10
properties = generate_properties(conn, neighborhoods, num_properties=500)  # Default: 100
users = generate_users(conn, num_users=50)  # Default: 20
generate_interactions(conn, users, properties, num_interactions=1000)  # Default: 200
```

### Add More Cities

Edit `CALIFORNIA_CITIES` dict in `generate_test_data.py`:

```python
CALIFORNIA_CITIES = {
    'Your City': {
        'median_price': 750000,
        'price_range': (500000, 1000000),
        'school_rating': (6, 9),
        'walk_score': (50, 75),
        'crime': 'low',
        'coords': (37.5, -122.0)
    },
    # ... existing cities
}
```

### Adjust Price Ranges

Modify the `price_range` in `CALIFORNIA_CITIES` to reflect current market conditions.

## 🐛 Troubleshooting

### "Table does not exist"
Run the schema setup first:
```bash
psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql
```

### "Connection refused"
Check if PostgreSQL is running:
```bash
# Mac
brew services list | grep postgresql

# Start if not running
brew services start postgresql
```

### "Permission denied"
Update your DB_PASSWORD in `.env` file with correct credentials.

### "Faker not found"
Install dependencies:
```bash
pip install -r requirements_data.txt
```

## 📚 Next Steps

1. ✅ Generate test data (you are here!)
2. Test RAG queries with different users
3. Test web UI (Streamlit/React)
4. Tune recommendation algorithms
5. Add more user interactions over time
6. Deploy to production with real data

## 🎉 You're Done!

Your database now has realistic test data. Start querying with:

```python
from loan_rag_setup import PersonalizedPropertyRAG

rag = PersonalizedPropertyRAG()
result = rag.query_with_personalization(1, "Show me properties perfect for my family")
print(result['answer'])
```

**Enjoy testing your AI-powered property recommendation system!** 🏠🤖
