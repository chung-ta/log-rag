# 🏠 Property Loan RAG System

An AI-powered property recommendation system that combines **Retrieval Augmented Generation (RAG)** with personalized user preferences to provide intelligent, context-aware property recommendations.

## 🌟 What This System Does

This system uses artificial intelligence to help users find their perfect property by:

- **Understanding Natural Language**: Ask questions like "I have a family of 8, which properties fit?" instead of complex database queries
- **Personalized Recommendations**: Learns from user preferences and behavior to suggest properties that truly match their needs
- **Intelligent Search**: Uses vector embeddings to find properties based on meaning, not just keywords
- **Context-Aware Responses**: Considers budget, family size, must-have features, and past interactions

### Example Queries

```
"Show me properties that fit my family"
"I need a home office and good schools. What do you recommend?"
"Compare properties in San Jose vs Fremont"
"What can I afford with my budget?"
```

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Start (5 Minutes)](#quick-start-5-minutes)
- [Running the Web Interface](#running-the-web-interface)
- [Detailed Setup Guide](#detailed-setup-guide)
- [Usage Examples](#usage-examples)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Architecture Overview](#architecture-overview)
- [API Costs](#api-costs)
- [Contributing](#contributing)

## 🔧 Prerequisites

Before you begin, make sure you have the following installed:

### Required Software

1. **Python 3.9+** - [Download Python](https://www.python.org/downloads/)
   ```bash
   python --version  # Should show 3.9 or higher
   ```

2. **Docker Desktop** - [Download Docker](https://www.docker.com/products/docker-desktop/)
   ```bash
   docker --version  # Should show version 20.0 or higher
   docker-compose --version
   ```

3. **Node.js 16+** (for web interface) - [Download Node.js](https://nodejs.org/)
   ```bash
   node --version  # Should show 16.0 or higher
   npm --version
   ```

4. **Git** (optional, for version control) - [Download Git](https://git-scm.com/downloads)

### Required Accounts

5. **OpenAI API Account** - [Sign up here](https://platform.openai.com/signup)
   - You'll need to add payment information
   - Get your API key from [API Keys page](https://platform.openai.com/api-keys)
   - Estimated cost for testing: $1-5

## 🚀 Quick Start (5 Minutes)

Follow these steps to get the system running quickly:

### Step 1: Clone or Download This Repository

```bash
# If using Git
git clone <repository-url>
cd loan-rag

# Or simply download and extract the ZIP file
```

### Step 2: Start the Database

```bash
# Start PostgreSQL in Docker (runs in background)
docker-compose up -d

# Verify it's running
docker ps
# You should see a container named "loan_rag_postgres"
```

### Step 3: Set Up Python Environment

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
# On Mac/Linux:
nano .env
# On Windows:
notepad .env

# Replace this line:
OPENAI_API_KEY=sk-your-openai-api-key-here
# With your actual API key from OpenAI
```

### Step 5: Initialize Database Schema

**Option A: Using Docker (Recommended - No psql installation needed)**

```bash
# Run psql through the Docker container
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql

# Verify tables were created
docker exec -it loan_rag_postgres psql -U postgres -d loandb -c "\dt"
```

**Option B: Using Local psql (If you have PostgreSQL installed)**

```bash
# Create all tables and indexes
psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql

# When prompted, enter password: postgres
```

**Don't have psql installed locally?**
- Mac: `brew install postgresql`
- Ubuntu/Debian: `sudo apt-get install postgresql-client`
- Or just use Option A (Docker method) - it's easier!

### Step 6: Generate Test Data

```bash
# This creates 100 properties, 20 users, and 200 interactions
python generate_test_data.py
```

### Step 7: Run the System!

```bash
# Test the system with example queries
python query_examples.py

# Or use the system directly
python loan_rag_system.py
```

🎉 **Congratulations!** Your AI property recommendation system is now running!

## 🌐 Running the Web Interface

Want to use the system through a web browser instead of command line? Follow these steps:

### Backend API (FastAPI)

```bash
# Make sure you're in the project root and virtual environment is activated
# Start the FastAPI server
python api.py

# Or use uvicorn directly for more control:
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

The API will start at `http://localhost:8000`

**Visit the interactive API docs:** `http://localhost:8000/docs`

### Frontend UI (React)

Open a **new terminal** (keep the backend running) and run:

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies (first time only)
npm install

# Start the React development server
npm start
```

The web interface will automatically open at `http://localhost:3000`

### Using the Web Interface

1. **Simple Queries:**
   - Leave "Enable Personalized Recommendations" unchecked
   - Type your query (e.g., "Show me properties under $1M")
   - Click "Ask AI"

2. **Personalized Queries:**
   - Check "Enable Personalized Recommendations"
   - Select a user from the dropdown
   - View their profile
   - Ask personalized questions (e.g., "What properties fit my family?")
   - Click "Ask AI"

3. **Try Example Queries:**
   - Click any of the example query buttons for quick tests

### Stopping the Servers

```bash
# Stop FastAPI backend: Press Ctrl+C in the backend terminal
# Stop React frontend: Press Ctrl+C in the frontend terminal
# Stop database: docker-compose down
```

## 📚 Detailed Setup Guide

### 1. Database Setup (PostgreSQL with Docker)

#### Starting the Database

The `docker-compose.yml` file configures a PostgreSQL 15 database:

```bash
# Start database (runs in background)
docker-compose up -d

# View logs
docker-compose logs -f postgres

# Stop database
docker-compose down

# Stop and remove data (WARNING: deletes all data!)
docker-compose down -v
```

#### Accessing the Database Directly

**Using Docker (No psql installation required):**

```bash
# Interactive psql session through Docker
docker exec -it loan_rag_postgres psql -U postgres -d loandb

# Run a single command
docker exec -it loan_rag_postgres psql -U postgres -d loandb -c "SELECT COUNT(*) FROM properties;"

# Execute a SQL file
docker exec -i loan_rag_postgres psql -U postgres -d loandb < your_file.sql
```

**Using Local psql (If installed):**

```bash
# Connect to the database
psql -h localhost -p 5470 -U postgres -d loandb

# Password: postgres (or whatever you set in .env)
```

**Useful SQL commands (works in both methods):**

```sql
-- List all tables
\dt

-- Count records in each table
SELECT 'properties' as table_name, COUNT(*) as count FROM properties
UNION ALL
SELECT 'users', COUNT(*) FROM users
UNION ALL
SELECT 'user_interactions', COUNT(*) FROM user_interactions;

-- View sample properties
SELECT property_id, address, city, bedrooms, property_value
FROM properties LIMIT 5;

-- Exit psql
\q
```

**Installing psql locally (optional):**
- **Mac:** `brew install postgresql`
- **Ubuntu/Debian:** `sudo apt-get install postgresql-client`
- **Windows:** Download from [PostgreSQL Downloads](https://www.postgresql.org/download/windows/)

### 2. Python Environment Setup

#### Creating a Virtual Environment

Virtual environments isolate your project dependencies:

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Your prompt should now show (venv)
```

#### Installing Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
pip list

# You should see packages like:
# - langchain
# - openai
# - chromadb
# - psycopg2-binary
# - python-dotenv
```

### 3. Environment Variables Configuration

The `.env` file stores sensitive configuration:

```bash
# Copy the example file
cp .env.example .env

# Edit the file
nano .env  # or your preferred editor
```

**Required variables:**

```bash
# Database connection
DB_HOST=localhost
DB_PORT=5470
DB_NAME=loandb
DB_USER=postgres
DB_PASSWORD=postgres

# OpenAI API (GET YOUR KEY FROM: https://platform.openai.com/api-keys)
OPENAI_API_KEY=sk-your-actual-api-key-here  # ⚠️ REQUIRED!
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
```

**Important:**
- Never commit `.env` to Git!
- The `.env` file is already in `.gitignore`
- Keep your API key secret

### 4. Database Schema Creation

Initialize all database tables:

```bash
# Run the schema file
psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql
```

This creates:
- **neighborhoods** - City and neighborhood data with school ratings
- **properties** - Property listings with specs and pricing
- **property_features** - Detailed amenities (pool, garage, etc.)
- **customers** - Customer information for loan tracking
- **loans** - Mortgage and loan data
- **users** - User profiles and preferences
- **user_interactions** - User behavior tracking (views, saves, etc.)
- **search_history** - Search patterns and queries
- **saved_properties** - User favorites

### 5. Test Data Generation

Generate realistic test data:

```bash
# Run the data generator
python generate_test_data.py
```

This creates:
- 10 California neighborhoods (San Jose, SF, Palo Alto, etc.)
- 100 properties ($350K-$5M range)
- 100 property feature records
- 100 customers and loans
- 20 user profiles
- 200 user interactions

**Customizing data generation:**

Edit `generate_test_data.py` and modify these values in the `main()` function:

```python
neighborhoods = generate_neighborhoods(conn, num_neighborhoods=20)  # Change 10 to 20
properties = generate_properties(conn, neighborhoods, num_properties=500)  # Change 100 to 500
```

## 💻 Usage Examples

### Example 1: Using the Main System

```python
from loan_rag_system import PersonalizedPropertyRAG

# Create RAG system
rag = PersonalizedPropertyRAG()

# Initialize (loads data and builds vector store)
rag.initialize_system()

# Simple query (no personalization)
result = rag.simple_query("Show me properties under $1 million")
print(result['answer'])

# Personalized query for a specific user
result = rag.query_with_personalization(
    user_id=1,
    natural_query="I have a family of 8. Which properties would work for us?"
)
print(result['answer'])

# Clean up when done
rag.close()
```

### Example 2: Running Pre-Made Examples

```bash
# Interactive mode - choose which example to run
python query_examples.py

# Run a specific example directly
python query_examples.py --example 1

# Run all examples (WARNING: costs $$)
python query_examples.py --all
```

### Example 3: Direct Database Queries

```python
import psycopg2
from psycopg2.extras import RealDictCursor

# Connect to database
conn = psycopg2.connect(
    host='localhost',
    port=5470,
    database='loandb',
    user='postgres',
    password='postgres'
)

cursor = conn.cursor(cursor_factory=RealDictCursor)

# Get properties with good schools
cursor.execute("""
    SELECT p.address, p.city, p.bedrooms, p.property_value,
           n.elementary_school_rating
    FROM properties p
    JOIN neighborhoods n ON p.neighborhood_id = n.neighborhood_id
    WHERE n.elementary_school_rating >= 8
    ORDER BY p.property_value ASC
    LIMIT 10;
""")

properties = cursor.fetchall()
for prop in properties:
    print(f"{prop['address']} - ${prop['property_value']:,.0f} - School: {prop['elementary_school_rating']}/10")

cursor.close()
conn.close()
```

## 📁 Project Structure

```
loan-rag/
│
├── README.md                    # This file - complete setup guide
├── COMPLETE_LLM_RAG_GUIDE.md   # Detailed technical documentation
├── SETUP_TEST_DATA.md          # Test data generation guide
│
├── docker-compose.yml          # PostgreSQL database container
├── schema.sql                  # Database schema (all tables)
│
├── .env.example                # Example environment variables
├── .env                        # Your actual config (DO NOT COMMIT!)
├── .gitignore                  # Git ignore file (protects sensitive data)
│
├── requirements.txt            # Python dependencies
├── requirements_data.txt       # Additional dependencies for data generation
│
├── loan_rag_system.py          # Main RAG system implementation
├── api.py                      # FastAPI REST API backend
├── generate_test_data.py       # Test data generator
├── query_examples.py           # Usage examples and demos
│
├── frontend/                   # React web interface
│   ├── package.json            # Node.js dependencies
│   ├── README.md               # Frontend setup guide
│   ├── public/
│   │   └── index.html          # HTML template
│   └── src/
│       ├── App.js              # Main React component
│       ├── App.css             # Styles
│       ├── index.js            # React entry point
│       └── index.css           # Global styles
│
└── chroma_db/                  # Vector store (created automatically)
```

## ⚙️ Configuration

### OpenAI Models

You can change which OpenAI models to use in `.env`:

```bash
# For better accuracy (more expensive):
OPENAI_MODEL=gpt-4

# For faster/cheaper responses (good for testing):
OPENAI_MODEL=gpt-3.5-turbo

# For embeddings:
OPENAI_EMBEDDING_MODEL=text-embedding-3-small  # Recommended
# OR
OPENAI_EMBEDDING_MODEL=text-embedding-3-large  # More accurate but 5x more expensive
```

### Database Configuration

Modify `docker-compose.yml` to change database settings:

```yaml
environment:
  POSTGRES_DB: loandb        # Database name
  POSTGRES_USER: postgres    # Username
  POSTGRES_PASSWORD: postgres # Password (CHANGE IN PRODUCTION!)

ports:
  - "5470:5470"              # Port mapping (host:container)
```

### Vector Store Configuration

Modify in `.env`:

```bash
CHROMA_PERSIST_DIRECTORY=./chroma_db  # Where to store vectors
CHROMA_COLLECTION_NAME=property_loans # Collection name
```

## 🔍 Troubleshooting

### Problem: "Database connection refused"

**Solution:**
```bash
# Check if Docker is running
docker ps

# If not, start the database
docker-compose up -d

# Check database logs
docker-compose logs postgres
```

### Problem: "OPENAI_API_KEY not found"

**Solution:**
```bash
# Make sure .env file exists
ls -la .env

# Check that it contains your API key
cat .env | grep OPENAI_API_KEY

# Make sure it starts with sk-
OPENAI_API_KEY=sk-your-key-here
```

### Problem: "Table does not exist"

**Solution:**
```bash
# Run the schema file to create tables
psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql
```

### Problem: "Module not found" errors

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Problem: "No properties found in database"

**Solution:**
```bash
# Generate test data
python generate_test_data.py

# Verify data was created
psql -h localhost -p 5470 -U postgres -d loandb -c "SELECT COUNT(*) FROM properties;"
```

### Problem: "OpenAI API rate limit exceeded"

**Solution:**
- Wait a few minutes and try again
- You may have exceeded your OpenAI usage limits
- Check your usage at: https://platform.openai.com/usage
- Consider upgrading your OpenAI plan if needed

### Problem: Vector store initialization takes forever

**Solution:**
- First initialization takes 1-2 minutes (creating embeddings for 100 properties)
- Subsequent runs are faster (vectors are cached)
- Use fewer properties for testing by modifying `generate_test_data.py`

### Problem: "Expected metadata value to be a str, int, float or bool, got X which is a <class 'decimal.Decimal'>"

**Solution:**
This error occurs when PostgreSQL Decimal types are passed to ChromaDB. The system has been updated to convert all Decimal values to Python float/int types. If you still see this error:

```bash
# Make sure you have the latest version of loan_rag_system.py
# The metadata conversion should handle all Decimal types automatically
```

### Problem: "You have insufficient permissions for this operation. Missing scopes: model.request"

**Solution:**
Your OpenAI API key doesn't have the required permissions:

```bash
# 1. Check your API key
cat .env | grep OPENAI_API_KEY

# 2. Get a new API key with proper permissions from:
#    https://platform.openai.com/api-keys

# 3. Make sure your key:
#    - Is not expired
#    - Has "model.request" scope enabled
#    - Is not a restricted key (or has embedding permissions)

# 4. Update your .env file
OPENAI_API_KEY=sk-your-new-key-here
```

### Problem: "column X does not exist" when running generate_test_data.py

**Solution:**
Schema and data generator are out of sync. This should be fixed in the current version, but if you encounter this:

```bash
# 1. Recreate the database schema
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql

# 2. Verify tables are created correctly
docker exec loan_rag_postgres psql -U postgres -d loandb -c "\dt"

# 3. Run data generator
python3 generate_test_data.py
```

### Problem: "port is already allocated" when starting Docker

**Solution:**
The default PostgreSQL port is already in use:

```bash
# Option 1: Stop the conflicting service
# Find what's using port 5470
lsof -i :5470

# Option 2: Change the port in docker-compose.yml
# Edit the ports section:
ports:
  - "5471:5432"  # Use a different port

# Then update DB_PORT in .env file:
DB_PORT=5471
```

### Problem: "psql: command not found"

**Solution:**
You don't have psql installed locally. Use Docker instead:

```bash
# Instead of: psql -h localhost -p 5470 -U postgres -d loandb -f schema.sql
# Use this:
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql

# For interactive psql:
docker exec -it loan_rag_postgres psql -U postgres -d loandb
```

### Problem: TypeError with Decimal and float multiplication

**Solution:**
Convert Decimal values to float before arithmetic operations. This has been fixed in generate_test_data.py:

```python
# Wrong:
loan_amount = property_value * random.uniform(0.6, 0.9)

# Correct:
property_value = float(cursor.fetchone()[0])
loan_amount = property_value * random.uniform(0.6, 0.9)
```

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                    (Natural Language Query)                  │
└─────────────────┬───────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────┐
│              PersonalizedPropertyRAG                         │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  1. Get User Profile & Interaction History            │  │
│  │     (from PostgreSQL)                                 │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│  ┌──────────────────────▼──────────────────────────────┐  │
│  │  2. Search Property Embeddings                        │  │
│  │     (Vector similarity in ChromaDB)                   │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│  ┌──────────────────────▼──────────────────────────────┐  │
│  │  3. Build Personalized Context                        │  │
│  │     (Combine user data + matching properties)         │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│  ┌──────────────────────▼──────────────────────────────┐  │
│  │  4. Generate Response with OpenAI GPT                 │  │
│  │     (Context-aware, personalized answer)              │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────┐
│              INTELLIGENT RESPONSE                            │
│   "Based on your family of 8 and budget of $1.5M,          │
│    I recommend Property X because..."                        │
└─────────────────────────────────────────────────────────────┘
```

### Key Components

1. **PostgreSQL Database** - Stores structured data (properties, users, interactions)
2. **ChromaDB Vector Store** - Stores embeddings for semantic search
3. **OpenAI GPT** - Generates natural language responses
4. **OpenAI Embeddings** - Converts text to vectors for similarity search
5. **LangChain** - Orchestrates RAG workflow

### How RAG Works

**RAG** = **Retrieval** (find relevant data) + **Augmented** (add to context) + **Generation** (AI response)

1. **User asks a question** in natural language
2. **System retrieves** relevant properties using vector similarity
3. **System augments** the query with user profile and property details
4. **AI generates** a personalized, context-aware response

## 💰 API Costs

Estimated costs for OpenAI API usage (as of 2024):

### During Development/Testing

- **Generating embeddings** (one-time): ~$0.10 for 100 properties
- **Each query**: ~$0.01-0.05 depending on complexity
- **Running all examples**: ~$0.50-2.00

### Cost-Saving Tips

1. **Use GPT-3.5-Turbo** instead of GPT-4 for testing (10x cheaper)
2. **Cache vector store** - embeddings are persisted to disk
3. **Limit test data** - use fewer properties during development
4. **Set usage limits** in OpenAI dashboard to prevent surprises

### Tracking Your Costs

Monitor usage at: https://platform.openai.com/usage

Set up billing alerts: https://platform.openai.com/account/billing/overview

## 📖 Additional Documentation

- **[COMPLETE_LLM_RAG_GUIDE.md](COMPLETE_LLM_RAG_GUIDE.md)** - Detailed technical documentation, architecture decisions, and advanced usage
- **[SETUP_TEST_DATA.md](SETUP_TEST_DATA.md)** - Complete guide for generating and customizing test data

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Report bugs** - Open an issue describing the problem
2. **Suggest features** - Open an issue with your idea
3. **Submit pull requests** - Fork, make changes, submit PR
4. **Improve documentation** - Help make guides clearer

## 📝 License

This project is provided as-is for educational and development purposes.

## 🙏 Acknowledgments

Built with:
- [LangChain](https://github.com/langchain-ai/langchain) - LLM application framework
- [OpenAI](https://openai.com/) - GPT models and embeddings
- [ChromaDB](https://www.trychroma.com/) - Vector database
- [PostgreSQL](https://www.postgresql.org/) - Relational database

---

## 📞 Getting Help

If you run into issues:

1. Check the [Troubleshooting](#troubleshooting) section above
2. Review the [Detailed Setup Guide](#detailed-setup-guide)
3. Check [COMPLETE_LLM_RAG_GUIDE.md](COMPLETE_LLM_RAG_GUIDE.md) for technical details
4. Search for error messages in the documentation

---

**Ready to get started?** Jump to [Quick Start](#quick-start-5-minutes) and have your system running in 5 minutes!

**Want to understand the system deeply?** Read [COMPLETE_LLM_RAG_GUIDE.md](COMPLETE_LLM_RAG_GUIDE.md) for comprehensive technical documentation.

**Need sample data?** See [SETUP_TEST_DATA.md](SETUP_TEST_DATA.md) for detailed data generation instructions.

🏠 **Happy Property Hunting with AI!** 🤖
