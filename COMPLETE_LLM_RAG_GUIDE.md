# Complete LLM and RAG Implementation Guide

## Table of Contents
1. [Overview](#overview)
2. [Core Technologies](#core-technologies)
3. [System Architecture](#system-architecture)
4. [Detailed Setup Instructions](#detailed-setup-instructions)
5. [Code Implementation Details](#code-implementation-details)
6. [Database Integration](#database-integration)
7. [Personalization & User Intelligence](#personalization--user-intelligence)
8. [RAG Pipeline Explanation](#rag-pipeline-explanation)
9. [Troubleshooting Guide](#troubleshooting-guide)
10. [Advanced Configurations](#advanced-configurations)
11. [Performance Optimization](#performance-optimization)
12. [Web Interface Integration](#web-interface-integration)

---

## Overview

This guide covers the complete implementation of a Property Loan RAG system using OpenAI's GPT models with Retrieval Augmented Generation capabilities, designed to work with your PostgreSQL database (loandb) containing loan and property information.

### What This System Does
- Uses OpenAI's GPT models for high-quality natural language understanding
- Ingests loan and property data from your PostgreSQL database
- Converts structured loan and property data into searchable documents
- Enables natural language queries like "Show me 3-bedroom properties" or "I have 10 family members, which properties fit?"
- Provides intelligent property recommendations based on family size, budget, and requirements
- Analyzes loan portfolios with property characteristics

### Key Benefits
- **Intelligent Answers**: GPT-4/3.5 provides superior understanding of property and loan queries
- **Property Awareness**: Understands bedrooms, square footage, property types, locations
- **Flexible Queries**: Ask in natural language about suitability, recommendations, comparisons
- **Fast Development**: Cloud API means no local model management
- **Scalable**: Handles any query volume without hardware constraints

---

## Core Technologies

### 1. OpenAI API - Cloud LLM Service
**What it is**: OpenAI's cloud-based API for accessing GPT models

**Key Features**:
- State-of-the-art language models (GPT-4, GPT-3.5)
- Fast, reliable cloud infrastructure
- Pay-per-use pricing (no upfront costs)
- Automatic updates to latest models
- High-quality embeddings for semantic search

**Available Models**:
```python
# Language Models
"gpt-4-turbo-preview"  # Most capable, best for complex analysis
"gpt-4"                # Stable GPT-4, excellent quality
"gpt-3.5-turbo"        # Fast and cost-effective

# Embedding Models
"text-embedding-3-small"   # Cost-effective, 1536 dimensions
"text-embedding-3-large"   # Highest quality, 3072 dimensions
"text-embedding-ada-002"   # Legacy, still good, 1536 dimensions
```

**Pricing (approximate)**:
- GPT-3.5 Turbo: $0.0005-0.0015 per 1K tokens (~$0.01 per query)
- GPT-4 Turbo: $0.01-0.03 per 1K tokens (~$0.10 per query)
- Embeddings: $0.00002 per 1K tokens (very affordable)

### 2. LangChain - LLM Application Framework
**What it is**: Python framework for building LLM-powered applications

**Core Components**:
- **Models**: Unified interface for any LLM
- **Prompts**: Template management
- **Chains**: Connect components into workflows
- **Memory**: Conversation history management
- **Document Loaders**: Ingest various file types
- **Vector Stores**: Store and search embeddings
- **Agents**: LLMs that can use tools

### 3. ChromaDB - Vector Database
**What it is**: Embedded vector database for storing and searching embeddings

**Features**:
- Local storage (no server needed)
- Fast similarity search
- Metadata filtering
- Persistent storage

### 4. PostgreSQL Integration
**Your Setup**:
- Database Name: `loandb`
- Port: `5432` (standard PostgreSQL port)
- Tables:
  - `loans` - Loan information (amount, interest rate, status, etc.)
  - `customers` - Customer details (credit score, income, etc.)
  - `properties` - Property details (bedrooms, bathrooms, square footage, location, etc.)
  - `payments` - Payment history
- Access: `psycopg2` Python library

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│            (Web: Streamlit/React, API: FastAPI)             │
└─────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                      RAG ORCHESTRATOR                        │
│                  (LoanPropertyRAG class)                     │
├─────────────────────────────────────────────────────────────┤
│  • Manages query processing                                  │
│  • Coordinates retrieval and generation                      │
│  • Handles chain execution                                   │
│  • Property-aware recommendations                            │
└─────────────────────────────────────────────────────────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                              ▼
┌───────────────────────────┐   ┌───────────────────────────┐
│    RETRIEVAL SYSTEM       │   │    GENERATION SYSTEM      │
├───────────────────────────┤   ├───────────────────────────┤
│  • Query → Embedding      │   │  • Context + Query        │
│  • Vector Search          │   │  • OpenAI GPT Processing  │
│  • Top-K Selection        │   │  • Answer Generation      │
│  • Property Filtering     │   │  • Recommendations        │
└───────────────────────────┘   └───────────────────────────┘
                │                              │
                ▼                              ▼
┌───────────────────────────┐   ┌───────────────────────────┐
│      VECTOR STORE         │   │     OpenAI API            │
│      (ChromaDB)           │   │   (GPT-4 / GPT-3.5)       │
├───────────────────────────┤   ├───────────────────────────┤
│  • Embedded vectors       │   │  • Cloud inference        │
│  • Property metadata      │   │  • High-quality responses │
│  • Similarity search      │   │  • Property understanding │
└───────────────────────────┘   └───────────────────────────┘
                │
                ▼
┌───────────────────────────────────────────────────────────┐
│                     DATA LAYER                             │
├───────────────────────────────────────────────────────────┤
│  PostgreSQL (loandb:5432)                                  │
│    • loans → Loan details (amount, rate, status)           │
│    • properties → Property info (bedrooms, sqft, location) │
│    • customers → Customer data (credit score, income)      │
│  Documents → Chunks → OpenAI Embeddings → Vectors          │
└───────────────────────────────────────────────────────────┘
```

---

## Detailed Setup Instructions

### Step 1: Environment Setup

```bash
# Navigate to working directory
cd /Users/chungta/Desktop/LLM-Test

# Create Python virtual environment
python3 -m venv llm_rag_env

# Activate environment
source llm_rag_env/bin/activate

# Upgrade pip
pip install --upgrade pip
```

### Step 2: Get OpenAI API Key

```bash
# 1. Go to https://platform.openai.com/api-keys
# 2. Sign up or log in
# 3. Click "Create new secret key"
# 4. Copy the key (starts with sk-...)
# 5. Save it securely - you'll add it to .env file later
```

**Cost Estimate**:
- Development/Testing: $5-20/month
- Production (moderate use): $50-200/month
- Set spending limits in OpenAI dashboard to control costs

### Step 3: Install Python Dependencies

```bash
# Core dependencies
pip install langchain==0.1.0
pip install langchain-community==0.1.0
pip install langchain-openai==0.0.5  # OpenAI integration
pip install chromadb==0.4.22
pip install openai==1.12.0

# Database and data processing
pip install psycopg2-binary==2.9.9
pip install pandas==2.1.4
pip install numpy==1.24.3

# Web framework (choose one or both)
pip install streamlit==1.31.0        # For Streamlit UI
pip install fastapi==0.109.0         # For REST API
pip install uvicorn[standard]==0.27.0  # FastAPI server

# Additional utilities
pip install python-dotenv==1.0.0  # For environment variables
pip install tqdm==4.66.1          # Progress bars
pip install colorama==0.4.6       # Colored output
```

**Complete requirements.txt**:
```txt
langchain==0.1.0
langchain-community==0.1.0
langchain-openai==0.0.5
chromadb==0.4.22
openai==1.12.0
psycopg2-binary==2.9.9
pandas==2.1.4
numpy==1.24.3
streamlit==1.31.0
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-dotenv==1.0.0
tqdm==4.66.1
colorama==0.4.6
pydantic==2.6.0
```

### Step 4: Create Database Schema

```sql
-- Create loandb database
CREATE DATABASE loandb;

-- Connect to loandb
\c loandb

-- Create properties table
CREATE TABLE properties (
  property_id SERIAL PRIMARY KEY,
  loan_id VARCHAR(50),
  address VARCHAR(255),
  city VARCHAR(100),
  state VARCHAR(50),
  zip_code VARCHAR(10),
  property_type VARCHAR(50),  -- single-family, condo, townhouse, multi-family
  bedrooms INTEGER,
  bathrooms DECIMAL(3,1),
  square_footage INTEGER,
  lot_size DECIMAL(10,2),
  year_built INTEGER,
  property_value DECIMAL(15,2),
  appraisal_date DATE,
  condition VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX idx_property_loan_id ON properties(loan_id);
CREATE INDEX idx_property_bedrooms ON properties(bedrooms);
CREATE INDEX idx_property_type ON properties(property_type);
CREATE INDEX idx_property_state ON properties(state);
CREATE INDEX idx_property_city ON properties(city);
```

### Step 5: Database Configuration

Create `.env` file for secure credentials:
```bash
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=loandb
DB_USER=postgres
DB_PASSWORD=your_secure_password

# OpenAI Configuration
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Optional: API Security
API_KEY=your-api-key-for-fastapi
SECRET_KEY=your-secret-key-for-jwt
```

**Security Note**: Add `.env` to your `.gitignore` file to prevent committing secrets!

### Step 6: Verify Database Connection

```python
# test_connection.py
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

try:
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        database=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD')
    )
    print("✓ Connected to loandb")

    # List tables
    cursor = conn.cursor()
    cursor.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
    """)
    tables = cursor.fetchall()
    print(f"Found {len(tables)} tables:")
    for table in tables:
        print(f"  - {table[0]}")

    # Check if properties table exists
    cursor.execute("""
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_name = 'properties'
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    if columns:
        print("\n✓ Properties table found with columns:")
        for col_name, col_type in columns:
            print(f"  - {col_name}: {col_type}")

    conn.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

---

## Code Implementation Details

### Core RAG Class Structure

```python
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

class LoanPropertyRAG:
    """Main RAG implementation for loan and property data"""

    def __init__(self):
        # OpenAI LLM Configuration
        self.llm = ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
            temperature=0.7,  # Creativity level (0-1)
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

        # OpenAI Embedding Model
        self.embeddings = OpenAIEmbeddings(
            model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

        # Text Processing
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,       # Larger chunks for property descriptions
            chunk_overlap=100,     # More overlap for context
            separators=["\n\n", "\n", ". ", " ", ""]
        )

        # Storage Configuration
        self.vectorstore_path = "./loan_property_vectorstore"
        self.vectorstore = None
        self.qa_chain = None

    def connect_to_db(self):
        """Connect to loandb database"""
        import psycopg2
        return psycopg2.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            database=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD')
        )
```

### Data Extraction Pipeline

```python
def extract_loan_property_data(self, conn, custom_query=None):
    """
    Extract loan and property data with flexible querying

    Args:
        conn: Database connection
        custom_query: Optional custom SQL query
    """
    if custom_query:
        query = custom_query
    else:
        # Default: Get all loan and property data with joins
        query = """
            SELECT
                l.*,
                c.customer_name,
                c.credit_score,
                c.annual_income,
                prop.property_id,
                prop.address,
                prop.city,
                prop.state,
                prop.zip_code,
                prop.property_type,
                prop.bedrooms,
                prop.bathrooms,
                prop.square_footage,
                prop.lot_size,
                prop.year_built,
                prop.property_value,
                prop.appraisal_date,
                prop.condition
            FROM loans l
            LEFT JOIN customers c ON l.customer_id = c.id
            LEFT JOIN properties prop ON l.loan_id = prop.loan_id
            ORDER BY l.loan_id
        """

    df = pd.read_sql(query, conn)

    # Data preprocessing
    df['loan_amount'] = pd.to_numeric(df['loan_amount'], errors='coerce')
    df['interest_rate'] = pd.to_numeric(df['interest_rate'], errors='coerce')
    df['property_value'] = pd.to_numeric(df['property_value'], errors='coerce')
    df['square_footage'] = pd.to_numeric(df['square_footage'], errors='coerce')

    # Calculate loan-to-value ratio
    df['ltv_ratio'] = df['loan_amount'] / df['property_value']

    # Calculate risk score
    df['loan_risk_score'] = self.calculate_risk_score(df)

    return df

def calculate_risk_score(self, df):
    """Calculate risk score based on multiple factors"""
    risk_score = 0
    
    # Credit score factor
    if 'credit_score' in df.columns:
        risk_score += (850 - df['credit_score']) / 850 * 30
    
    # Debt-to-income ratio
    if all(col in df.columns for col in ['loan_amount', 'annual_income']):
        dti = df['loan_amount'] / df['annual_income']
        risk_score += dti * 40
    
    # Payment history
    if 'payment_status' in df.columns:
        late_payments = (df['payment_status'] == 'late').sum()
        risk_score += late_payments * 10
    
    return risk_score
```

### Document Creation with Rich Context (Including Property Data)

```python
def create_documents_from_loans(self, df):
    """
    Convert loan and property records to rich documents with context
    """
    documents = []

    # Group by loan_id for complete loan context
    grouped = df.groupby('loan_id')

    for loan_id, group in grouped:
        # Create comprehensive loan + property document
        loan_doc = f"""
        LOAN PROFILE
        ============
        Loan ID: {loan_id}
        Customer: {group['customer_name'].iloc[0]}

        LOAN DETAILS
        ------------
        Amount: ${group['loan_amount'].iloc[0]:,.2f}
        Interest Rate: {group['interest_rate'].iloc[0]}%
        Term: {group['loan_term'].iloc[0]} months
        Status: {group['loan_status'].iloc[0]}
        Origination Date: {group['origination_date'].iloc[0]}
        Loan-to-Value Ratio: {group['ltv_ratio'].iloc[0]:.2%}

        CUSTOMER PROFILE
        ----------------
        Credit Score: {group['credit_score'].iloc[0]}
        Annual Income: ${group['annual_income'].iloc[0]:,.2f}
        Debt-to-Income Ratio: {group['loan_amount'].iloc[0] / group['annual_income'].iloc[0]:.2%}

        PROPERTY DETAILS
        ----------------
        Address: {group['address'].iloc[0]}, {group['city'].iloc[0]}, {group['state'].iloc[0]} {group['zip_code'].iloc[0]}
        Property Type: {group['property_type'].iloc[0]}
        Bedrooms: {group['bedrooms'].iloc[0]}
        Bathrooms: {group['bathrooms'].iloc[0]}
        Square Footage: {group['square_footage'].iloc[0]:,} sq ft
        Lot Size: {group['lot_size'].iloc[0]:.2f} acres
        Year Built: {group['year_built'].iloc[0]}
        Property Value: ${group['property_value'].iloc[0]:,.2f}
        Condition: {group['condition'].iloc[0]}
        Price per Sq Ft: ${group['property_value'].iloc[0] / group['square_footage'].iloc[0]:.2f}

        SUITABILITY ANALYSIS
        --------------------
        Recommended for family size: {self.calculate_suitable_family_size(group['bedrooms'].iloc[0], group['square_footage'].iloc[0])}
        Space per person (4 people): {group['square_footage'].iloc[0] / 4:.0f} sq ft
        Space per person (10 people): {group['square_footage'].iloc[0] / 10:.0f} sq ft

        RISK ASSESSMENT
        ---------------
        Risk Score: {group['loan_risk_score'].iloc[0]:.2f}
        Risk Category: {self.categorize_risk(group['loan_risk_score'].iloc[0])}
        """

        # Create metadata for filtering and search
        metadata = {
            'loan_id': str(loan_id),
            'customer_name': group['customer_name'].iloc[0],
            'loan_amount': float(group['loan_amount'].iloc[0]),
            'loan_status': group['loan_status'].iloc[0],
            'risk_score': float(group['loan_risk_score'].iloc[0]),
            'credit_score': int(group['credit_score'].iloc[0]),
            'property_address': group['address'].iloc[0],
            'city': group['city'].iloc[0],
            'state': group['state'].iloc[0],
            'property_type': group['property_type'].iloc[0],
            'bedrooms': int(group['bedrooms'].iloc[0]),
            'bathrooms': float(group['bathrooms'].iloc[0]),
            'square_footage': int(group['square_footage'].iloc[0]),
            'property_value': float(group['property_value'].iloc[0]),
            'ltv_ratio': float(group['ltv_ratio'].iloc[0])
        }

        documents.append(Document(
            page_content=loan_doc,
            metadata=metadata
        ))

    return documents

def calculate_suitable_family_size(self, bedrooms, square_footage):
    """Calculate recommended family size based on property characteristics"""
    # Rule of thumb: 1-2 people per bedroom, 300-400 sq ft per person
    by_bedrooms = bedrooms * 2
    by_sqft = int(square_footage / 300)
    recommended = min(by_bedrooms, by_sqft)
    return f"{max(1, recommended-2)}-{recommended} people"
```

### Vector Store Creation and Management

```python
def create_vectorstore(self, documents, batch_size=100):
    """
    Create vector store with batch processing for large datasets
    """
    print(f"Creating vector store from {len(documents)} documents...")
    
    # Split documents into chunks
    all_splits = []
    for doc in tqdm(documents, desc="Splitting documents"):
        splits = self.text_splitter.split_documents([doc])
        all_splits.extend(splits)
    
    print(f"Created {len(all_splits)} text chunks")
    
    # Create embeddings in batches
    if len(all_splits) > batch_size:
        # Process in batches for large datasets
        self.vectorstore = Chroma(
            persist_directory=self.vectorstore_path,
            embedding_function=self.embeddings
        )
        
        for i in tqdm(range(0, len(all_splits), batch_size), 
                      desc="Creating embeddings"):
            batch = all_splits[i:i+batch_size]
            self.vectorstore.add_documents(batch)
    else:
        # Process all at once for small datasets
        self.vectorstore = Chroma.from_documents(
            documents=all_splits,
            embedding=self.embeddings,
            persist_directory=self.vectorstore_path
        )
    
    # Persist to disk
    self.vectorstore.persist()
    print(f"✓ Vector store saved to {self.vectorstore_path}")
```

### Advanced Query Chain Configuration

```python
def create_qa_chain(self, chain_type="stuff", retriever_kwargs=None):
    """
    Create customizable QA chain
    
    Args:
        chain_type: "stuff", "map_reduce", "refine", or "map_rerank"
        retriever_kwargs: Custom retriever settings
    """
    if not self.vectorstore:
        self.load_vectorstore()
    
    # Default retriever settings
    if retriever_kwargs is None:
        retriever_kwargs = {
            "search_type": "similarity",  # or "mmr" for diversity
            "search_kwargs": {
                "k": 5,  # Number of documents to retrieve
                "score_threshold": 0.5  # Minimum relevance score
            }
        }
    
    # Create custom prompt template
    prompt_template = """
    You are a financial analyst assistant specializing in loan portfolio analysis.
    Use the following loan records to answer the question accurately.
    If you need to calculate statistics, show your work.
    
    Context:
    {context}
    
    Question: {question}
    
    Answer: Let me analyze the loan data to answer your question.
    """
    
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Create retriever
    retriever = self.vectorstore.as_retriever(**retriever_kwargs)
    
    # Create QA chain with custom prompt
    self.qa_chain = RetrievalQA.from_chain_type(
        llm=self.llm,
        chain_type=chain_type,
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": prompt}
    )
    
    return self.qa_chain
```

---

## Database Integration

### Exploring Database Schema

```python
def explore_database_schema(conn):
    """
    Comprehensive database exploration
    """
    cursor = conn.cursor()
    
    # Get all schemas
    cursor.execute("""
        SELECT schema_name 
        FROM information_schema.schemata
        WHERE schema_name NOT IN ('pg_catalog', 'information_schema')
    """)
    schemas = cursor.fetchall()
    print(f"Schemas: {[s[0] for s in schemas]}")
    
    # Get all tables with row counts
    cursor.execute("""
        SELECT 
            schemaname,
            tablename,
            n_live_tup as row_count
        FROM pg_stat_user_tables
        ORDER BY n_live_tup DESC
    """)
    tables = cursor.fetchall()
    
    for schema, table, count in tables:
        print(f"{schema}.{table}: {count:,} rows")
        
        # Get columns for each table
        cursor.execute(f"""
            SELECT 
                column_name,
                data_type,
                is_nullable,
                column_default
            FROM information_schema.columns
            WHERE table_schema = '{schema}'
            AND table_name = '{table}'
            ORDER BY ordinal_position
        """)
        columns = cursor.fetchall()
        
        for col_name, dtype, nullable, default in columns:
            null_str = "NULL" if nullable == 'YES' else "NOT NULL"
            default_str = f"DEFAULT {default}" if default else ""
            print(f"  - {col_name}: {dtype} {null_str} {default_str}")
    
    # Get foreign key relationships
    cursor.execute("""
        SELECT
            tc.table_schema,
            tc.table_name,
            kcu.column_name,
            ccu.table_schema AS foreign_table_schema,
            ccu.table_name AS foreign_table_name,
            ccu.column_name AS foreign_column_name
        FROM information_schema.table_constraints AS tc
        JOIN information_schema.key_column_usage AS kcu
            ON tc.constraint_name = kcu.constraint_name
            AND tc.table_schema = kcu.table_schema
        JOIN information_schema.constraint_column_usage AS ccu
            ON ccu.constraint_name = tc.constraint_name
            AND ccu.table_schema = tc.table_schema
        WHERE tc.constraint_type = 'FOREIGN KEY'
    """)
    
    foreign_keys = cursor.fetchall()
    if foreign_keys:
        print("\nForeign Key Relationships:")
        for fk in foreign_keys:
            print(f"  {fk[1]}.{fk[2]} -> {fk[4]}.{fk[5]}")
    
    cursor.close()
```

### Custom SQL Queries for Specific Insights

```python
# High-risk loans
high_risk_query = """
    SELECT l.*, c.credit_score
    FROM loans l
    JOIN customers c ON l.customer_id = c.id
    WHERE c.credit_score < 650
    OR l.loan_amount > c.annual_income * 0.5
    OR l.loan_status IN ('defaulted', 'delinquent')
"""

# Payment performance analysis
payment_analysis_query = """
    SELECT 
        l.loan_id,
        l.loan_amount,
        COUNT(p.payment_id) as total_payments,
        SUM(CASE WHEN p.payment_status = 'on_time' THEN 1 ELSE 0 END) as on_time_payments,
        SUM(p.payment_amount) as total_paid,
        l.loan_amount - SUM(p.payment_amount) as remaining_balance
    FROM loans l
    LEFT JOIN payments p ON l.loan_id = p.loan_id
    GROUP BY l.loan_id, l.loan_amount
"""

# Portfolio summary
portfolio_summary_query = """
    SELECT 
        COUNT(DISTINCT loan_id) as total_loans,
        SUM(loan_amount) as total_portfolio_value,
        AVG(loan_amount) as avg_loan_size,
        AVG(interest_rate) as avg_interest_rate,
        COUNT(CASE WHEN loan_status = 'active' THEN 1 END) as active_loans,
        COUNT(CASE WHEN loan_status = 'defaulted' THEN 1 END) as defaulted_loans,
        SUM(CASE WHEN loan_status = 'defaulted' THEN loan_amount ELSE 0 END) as defaulted_value
    FROM loans
"""
```

---

## Personalization & User Intelligence

This section covers how to enhance your database to capture user preferences, behavior, and enable AI-powered personalized recommendations using OpenAI.

### Why Personalization Matters

**Without Personalization:**
- "Show me 3-bedroom homes" → Generic results
- Same results for everyone
- No learning from user behavior

**With Personalization:**
- "Show me 3-bedroom homes" → Results tailored to YOUR family of 10, school priorities, budget
- Learns from what you view, save, dismiss
- Gets smarter with every interaction

---

### Enhanced Database Schema

#### 1. User Profiles & Preferences

```sql
-- Core user information and preferences
CREATE TABLE users (
  user_id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  full_name VARCHAR(255),
  phone VARCHAR(20),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_active TIMESTAMP,

  -- Family & Lifestyle
  family_size INTEGER,
  has_children BOOLEAN,
  has_pets BOOLEAN,
  pet_types VARCHAR[],  -- ['dog', 'cat']
  ages_of_children INTEGER[],

  -- Budget Constraints
  min_budget DECIMAL(15,2),
  max_budget DECIMAL(15,2),
  max_monthly_payment DECIMAL(10,2),
  down_payment_available DECIMAL(15,2),

  -- Property Preferences
  preferred_bedrooms_min INTEGER,
  preferred_bedrooms_max INTEGER,
  preferred_bathrooms_min DECIMAL(3,1),
  preferred_sqft_min INTEGER,
  preferred_property_types VARCHAR[],  -- ['single-family', 'townhouse']

  -- Location Preferences
  preferred_cities VARCHAR[],
  preferred_states VARCHAR[],
  max_commute_minutes INTEGER,
  work_location_lat DECIMAL(10,8),
  work_location_lon DECIMAL(11,8),

  -- Lifestyle Priorities (1-10 scale)
  priority_school_quality INTEGER,
  priority_walkability INTEGER,
  priority_public_transit INTEGER,
  priority_nightlife INTEGER,
  priority_quiet_neighborhood INTEGER,
  priority_outdoor_space INTEGER,

  -- Must-Have Features
  must_have_garage BOOLEAN,
  must_have_yard BOOLEAN,
  must_have_home_office BOOLEAN,
  must_have_updated_kitchen BOOLEAN,

  -- Deal Breakers
  no_hoa BOOLEAN,
  no_stairs BOOLEAN,
  no_busy_street BOOLEAN,

  -- Financial Profile
  credit_score INTEGER,
  annual_income DECIMAL(15,2),
  employment_status VARCHAR(50),
  pre_approved BOOLEAN,
  pre_approval_amount DECIMAL(15,2)
);

CREATE INDEX idx_users_budget ON users(min_budget, max_budget);
CREATE INDEX idx_users_bedrooms ON users(preferred_bedrooms_min, preferred_bedrooms_max);
CREATE INDEX idx_users_location ON users USING gin(preferred_cities);
```

#### 2. User Interaction Tracking

```sql
-- Track what users actually do (more valuable than what they say!)
CREATE TABLE user_interactions (
  interaction_id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(user_id),
  property_id INTEGER REFERENCES properties(property_id),
  interaction_type VARCHAR(50),  -- 'viewed', 'saved', 'shared', 'scheduled_tour', 'dismissed', 'inquired'
  interaction_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

  -- Detailed interaction data
  time_spent_seconds INTEGER,
  scroll_depth_percentage INTEGER,
  photos_viewed INTEGER,

  -- Implicit feedback
  clicked_from_recommendation BOOLEAN,
  recommendation_position INTEGER,

  -- Explicit feedback
  user_rating INTEGER,  -- 1-5 stars
  feedback_text TEXT,
  not_interested_reason VARCHAR(100),  -- 'too_expensive', 'wrong_location', 'too_small'

  -- Context
  device_type VARCHAR(20),
  source_page VARCHAR(100)
);

CREATE INDEX idx_interactions_user ON user_interactions(user_id, interaction_timestamp DESC);
CREATE INDEX idx_interactions_type ON user_interactions(interaction_type);
```

#### 3. Enhanced Property Features

```sql
-- Comprehensive property characteristics
CREATE TABLE property_features (
  feature_id SERIAL PRIMARY KEY,
  property_id INTEGER REFERENCES properties(property_id),

  -- Amenities
  has_pool BOOLEAN,
  has_spa BOOLEAN,
  has_fireplace BOOLEAN,
  has_ac BOOLEAN,
  has_heating VARCHAR(50),
  has_solar_panels BOOLEAN,
  has_ev_charger BOOLEAN,

  -- Parking
  garage_spaces INTEGER,
  driveway_spaces INTEGER,
  street_parking BOOLEAN,

  -- Outdoor Space
  has_backyard BOOLEAN,
  backyard_sqft INTEGER,
  has_front_yard BOOLEAN,
  has_patio BOOLEAN,
  has_deck BOOLEAN,
  fenced_yard BOOLEAN,

  -- Interior Features
  has_home_office BOOLEAN,
  has_bonus_room BOOLEAN,
  has_finished_basement BOOLEAN,
  has_attic_storage BOOLEAN,
  has_walk_in_closets BOOLEAN,
  master_bedroom_main_floor BOOLEAN,

  -- Kitchen
  kitchen_updated BOOLEAN,
  kitchen_update_year INTEGER,
  has_granite_counters BOOLEAN,
  has_stainless_appliances BOOLEAN,
  has_island BOOLEAN,

  -- Appliances Included
  includes_washer_dryer BOOLEAN,
  includes_refrigerator BOOLEAN,
  includes_dishwasher BOOLEAN,

  -- Utilities
  utilities_included VARCHAR[],
  average_monthly_utilities DECIMAL(10,2),

  -- HOA
  has_hoa BOOLEAN,
  hoa_fee_monthly DECIMAL(10,2),
  hoa_includes VARCHAR[],

  -- Accessibility
  wheelchair_accessible BOOLEAN,
  single_story BOOLEAN,
  wide_doorways BOOLEAN,

  -- Recent Updates
  roof_year INTEGER,
  hvac_year INTEGER,
  water_heater_year INTEGER,
  windows_year INTEGER,

  -- Energy Efficiency
  energy_rating VARCHAR(10),
  insulation_quality VARCHAR(20)
);

CREATE INDEX idx_features_property ON property_features(property_id);
CREATE INDEX idx_features_amenities ON property_features(has_pool, has_backyard, has_home_office);
```

#### 4. Neighborhood Intelligence

```sql
-- Location-based data for better matching
CREATE TABLE neighborhoods (
  neighborhood_id SERIAL PRIMARY KEY,
  city VARCHAR(100),
  state VARCHAR(50),
  zip_code VARCHAR(10),
  neighborhood_name VARCHAR(255),

  -- Demographics
  median_household_income DECIMAL(15,2),
  population_density INTEGER,
  average_age DECIMAL(4,1),

  -- Schools
  elementary_school_name VARCHAR(255),
  elementary_school_rating DECIMAL(3,1),
  middle_school_name VARCHAR(255),
  middle_school_rating DECIMAL(3,1),
  high_school_name VARCHAR(255),
  high_school_rating DECIMAL(3,1),

  -- Walkability & Transit
  walk_score INTEGER,
  transit_score INTEGER,
  bike_score INTEGER,

  -- Amenities Proximity (miles)
  distance_to_grocery DECIMAL(5,2),
  distance_to_hospital DECIMAL(5,2),
  distance_to_park DECIMAL(5,2),
  distance_to_restaurants DECIMAL(5,2),

  -- Safety
  crime_rating VARCHAR(20),
  police_response_time_minutes INTEGER,

  -- Lifestyle
  nightlife_rating INTEGER,
  restaurant_diversity_score INTEGER,
  outdoor_activities_score INTEGER,

  -- Market Data
  median_home_price DECIMAL(15,2),
  price_trend_6_months DECIMAL(5,2),
  days_on_market_average INTEGER,

  -- Coordinates
  center_lat DECIMAL(10,8),
  center_lon DECIMAL(11,8)
);

CREATE INDEX idx_neighborhoods_location ON neighborhoods(city, state);
CREATE INDEX idx_neighborhoods_schools ON neighborhoods(elementary_school_rating, high_school_rating);

-- Link properties to neighborhoods
ALTER TABLE properties ADD COLUMN neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id);
```

#### 5. Search History

```sql
-- Track search patterns
CREATE TABLE search_history (
  search_id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(user_id),
  search_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  search_query TEXT,
  bedrooms_searched INTEGER,
  max_price_searched DECIMAL(15,2),
  location_searched VARCHAR(255),
  results_count INTEGER,
  results_clicked INTEGER[],
  time_on_results_page_seconds INTEGER,
  refined_search BOOLEAN,
  device_type VARCHAR(20),
  session_id VARCHAR(255)
);

CREATE INDEX idx_search_user ON search_history(user_id, search_timestamp DESC);
```

#### 6. Saved Properties

```sql
-- Strong buy signals
CREATE TABLE saved_properties (
  saved_id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(user_id),
  property_id INTEGER REFERENCES properties(property_id),
  saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  user_notes TEXT,
  user_rating INTEGER,
  tags VARCHAR[],
  shared_with_emails VARCHAR[],
  shared_at TIMESTAMP,
  tour_scheduled BOOLEAN,
  tour_date TIMESTAMP,
  offer_made BOOLEAN,
  offer_amount DECIMAL(15,2)
);

CREATE INDEX idx_saved_user ON saved_properties(user_id);
CREATE INDEX idx_saved_property ON saved_properties(property_id);
```

---

### Python Code for Personalized Queries

#### Complete Personalized RAG Class

```python
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from typing import Dict, List, Optional
import psycopg2
import pandas as pd
from datetime import datetime

class PersonalizedPropertyRAG:
    """Enhanced RAG with user personalization"""

    def __init__(self):
        self.llm = ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview"),
            temperature=0.7,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

        self.embeddings = OpenAIEmbeddings(
            model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

    def get_user_profile(self, user_id: int) -> Dict:
        """Retrieve complete user profile"""
        conn = self.connect_to_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                user_id, full_name, family_size, has_children,
                min_budget, max_budget, max_monthly_payment,
                preferred_bedrooms_min, preferred_bedrooms_max,
                preferred_bathrooms_min, preferred_sqft_min,
                preferred_cities, preferred_property_types,
                priority_school_quality, priority_outdoor_space,
                must_have_yard, must_have_home_office,
                no_busy_street, credit_score, annual_income,
                pre_approved, pre_approval_amount
            FROM users
            WHERE user_id = %s
        """, (user_id,))

        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return {
            'user_id': row[0],
            'full_name': row[1],
            'family_size': row[2],
            'has_children': row[3],
            'min_budget': row[4],
            'max_budget': row[5],
            'max_monthly_payment': row[6],
            'preferred_bedrooms_min': row[7],
            'preferred_bedrooms_max': row[8],
            'preferred_bathrooms_min': row[9],
            'preferred_sqft_min': row[10],
            'preferred_cities': row[11],
            'preferred_property_types': row[12],
            'priority_school_quality': row[13],
            'priority_outdoor_space': row[14],
            'must_have_yard': row[15],
            'must_have_home_office': row[16],
            'no_busy_street': row[17],
            'credit_score': row[18],
            'annual_income': row[19],
            'pre_approved': row[20],
            'pre_approval_amount': row[21]
        }

    def get_user_interaction_history(self, user_id: int, limit: int = 10) -> List[Dict]:
        """Get recent user interactions"""
        conn = self.connect_to_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                ui.interaction_type,
                ui.interaction_timestamp,
                ui.feedback_text,
                ui.not_interested_reason,
                ui.user_rating,
                p.address,
                p.bedrooms,
                p.property_value
            FROM user_interactions ui
            JOIN properties p ON ui.property_id = p.property_id
            WHERE ui.user_id = %s
            ORDER BY ui.interaction_timestamp DESC
            LIMIT %s
        """, (user_id, limit))

        interactions = []
        for row in cursor.fetchall():
            interactions.append({
                'type': row[0],
                'timestamp': row[1],
                'feedback': row[2],
                'reason': row[3],
                'rating': row[4],
                'property_address': row[5],
                'bedrooms': row[6],
                'price': row[7]
            })

        conn.close()
        return interactions

    def get_personalized_properties(self, user_id: int, limit: int = 10) -> pd.DataFrame:
        """Get properties matching user preferences"""
        profile = self.get_user_profile(user_id)

        if not profile:
            raise ValueError(f"User {user_id} not found")

        conn = self.connect_to_db()

        query = """
            SELECT
                p.*,
                pf.*,
                n.elementary_school_rating,
                n.high_school_rating,
                n.crime_rating,
                n.walk_score
            FROM properties p
            LEFT JOIN property_features pf ON p.property_id = pf.property_id
            LEFT JOIN neighborhoods n ON p.neighborhood_id = n.neighborhood_id
            WHERE
                p.bedrooms >= %(min_bedrooms)s
                AND p.bedrooms <= %(max_bedrooms)s
                AND p.property_value >= %(min_budget)s
                AND p.property_value <= %(max_budget)s
                AND p.square_footage >= %(min_sqft)s
                AND (%(must_yard)s = FALSE OR pf.has_backyard = TRUE)
                AND (%(must_office)s = FALSE OR pf.has_home_office = TRUE)
                AND (p.city = ANY(%(cities)s) OR %(cities)s IS NULL)
            ORDER BY
                CASE WHEN n.elementary_school_rating >= 8 THEN 1 ELSE 2 END,
                p.property_value ASC
            LIMIT %(limit)s
        """

        params = {
            'min_bedrooms': profile['preferred_bedrooms_min'],
            'max_bedrooms': profile['preferred_bedrooms_max'],
            'min_budget': profile['min_budget'],
            'max_budget': profile['max_budget'],
            'min_sqft': profile['preferred_sqft_min'],
            'must_yard': profile['must_have_yard'],
            'must_office': profile['must_have_home_office'],
            'cities': profile['preferred_cities'],
            'limit': limit
        }

        df = pd.read_sql(query, conn, params=params)
        conn.close()

        return df

    def build_personalized_context(self, user_id: int, natural_query: str) -> str:
        """Build rich context for OpenAI"""
        profile = self.get_user_profile(user_id)
        interactions = self.get_user_interaction_history(user_id)
        properties = self.get_personalized_properties(user_id, limit=5)

        # Build user profile summary
        profile_summary = f"""
USER PROFILE: {profile['full_name']}
================================
Family Size: {profile['family_size']} people
Budget: ${profile['min_budget']:,.0f} - ${profile['max_budget']:,.0f}
Max Monthly Payment: ${profile['max_monthly_payment']:,.0f}

PREFERENCES:
- Bedrooms: {profile['preferred_bedrooms_min']}-{profile['preferred_bedrooms_max']}
- Bathrooms: {profile['preferred_bathrooms_min']}+
- Min Square Footage: {profile['preferred_sqft_min']:,} sq ft
- Preferred Locations: {', '.join(profile['preferred_cities'] or ['Any'])}
- School Priority: {profile['priority_school_quality']}/10
- Outdoor Space Priority: {profile['priority_outdoor_space']}/10

MUST-HAVES:
- Yard: {'Yes' if profile['must_have_yard'] else 'No'}
- Home Office: {'Yes' if profile['must_have_home_office'] else 'No'}
- Avoid Busy Streets: {'Yes' if profile['no_busy_street'] else 'No'}

FINANCIAL:
- Credit Score: {profile['credit_score']}
- Annual Income: ${profile['annual_income']:,.0f}
- Pre-approved: {'Yes' if profile['pre_approved'] else 'No'}
- Pre-approval Amount: ${profile['pre_approval_amount']:,.0f}
        """

        # Build interaction history summary
        if interactions:
            interaction_summary = "\nRECENT BEHAVIOR:\n"
            for i in interactions[:5]:
                interaction_summary += f"- {i['type'].upper()}: {i['property_address']} "
                interaction_summary += f"({i['bedrooms']} bed, ${i['price']:,.0f})"
                if i['feedback']:
                    interaction_summary += f" - '{i['feedback']}'"
                if i['reason']:
                    interaction_summary += f" - Reason: {i['reason']}"
                interaction_summary += "\n"
        else:
            interaction_summary = "\nRECENT BEHAVIOR: No previous interactions\n"

        # Build property listings
        property_listings = "\nAVAILABLE PROPERTIES:\n" + "="*50 + "\n"
        for idx, prop in properties.iterrows():
            property_listings += f"""
Property #{idx+1}: {prop['address']}, {prop['city']}, {prop['state']}
- Price: ${prop['property_value']:,.0f}
- Bedrooms: {prop['bedrooms']}, Bathrooms: {prop['bathrooms']}
- Square Footage: {prop['square_footage']:,} sq ft
- Property Type: {prop['property_type']}
- Lot Size: {prop['lot_size']:.2f} acres
- Year Built: {prop['year_built']}
- Condition: {prop['condition']}

Features:
- Pool: {'Yes' if prop.get('has_pool') else 'No'}
- Garage: {prop.get('garage_spaces', 0)} spaces
- Backyard: {'Yes' if prop.get('has_backyard') else 'No'}
- Home Office: {'Yes' if prop.get('has_home_office') else 'No'}
- Solar Panels: {'Yes' if prop.get('has_solar_panels') else 'No'}

Neighborhood:
- Elementary School Rating: {prop.get('elementary_school_rating', 'N/A')}/10
- High School Rating: {prop.get('high_school_rating', 'N/A')}/10
- Crime Rating: {prop.get('crime_rating', 'N/A')}
- Walk Score: {prop.get('walk_score', 'N/A')}/100

Financial:
- Monthly Payment (est): ${self.estimate_monthly_payment(prop['property_value'], profile['down_payment_available']):,.0f}
- Space per Person: {int(prop['square_footage'] / profile['family_size'])} sq ft
- LTV Ratio: {(prop['property_value'] - profile['down_payment_available']) / prop['property_value']:.1%}

---
"""

        full_context = profile_summary + interaction_summary + property_listings
        return full_context

    def estimate_monthly_payment(self, price: float, down_payment: float,
                                 interest_rate: float = 0.07, years: int = 30) -> float:
        """Calculate estimated monthly mortgage payment"""
        principal = price - down_payment
        monthly_rate = interest_rate / 12
        num_payments = years * 12

        if monthly_rate == 0:
            return principal / num_payments

        monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / \
                         ((1 + monthly_rate)**num_payments - 1)

        # Add estimated property tax and insurance (assume 1.5% annually)
        monthly_payment += (price * 0.015) / 12

        return monthly_payment

    def query_with_personalization(self, user_id: int, natural_query: str) -> Dict:
        """Main query function with full personalization"""

        # Build context
        context = self.build_personalized_context(user_id, natural_query)

        # Create personalized prompt
        prompt = f"""
{context}

USER QUESTION: "{natural_query}"

As a real estate advisor, provide a personalized recommendation that:
1. References the user's specific needs and priorities
2. Explains WHY each property matches (or doesn't match) their requirements
3. Addresses their budget, family size, and must-haves
4. Uses their interaction history to avoid repeating past mistakes
5. Provides actionable next steps

Be specific, use actual numbers, and explain your reasoning clearly.
"""

        # Send to OpenAI
        response = self.llm.invoke(prompt)

        # Log interaction
        self.log_interaction(user_id, natural_query, response.content)

        return {
            'answer': response.content,
            'context_used': context,
            'timestamp': datetime.now()
        }

    def log_interaction(self, user_id: int, query: str, response: str):
        """Log user query for future learning"""
        conn = self.connect_to_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO search_history
            (user_id, search_query, search_timestamp)
            VALUES (%s, %s, NOW())
        """, (user_id, query))

        conn.commit()
        conn.close()

    def track_property_view(self, user_id: int, property_id: int,
                           time_spent: int, clicked_from_recommendation: bool = False):
        """Track when user views a property"""
        conn = self.connect_to_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO user_interactions
            (user_id, property_id, interaction_type, time_spent_seconds,
             clicked_from_recommendation, interaction_timestamp)
            VALUES (%s, %s, 'viewed', %s, %s, NOW())
        """, (user_id, property_id, time_spent, clicked_from_recommendation))

        conn.commit()
        conn.close()

    def save_property(self, user_id: int, property_id: int, notes: str = None):
        """Save property to user's favorites"""
        conn = self.connect_to_db()
        cursor = conn.cursor()

        # Add to saved properties
        cursor.execute("""
            INSERT INTO saved_properties (user_id, property_id, user_notes, saved_at)
            VALUES (%s, %s, %s, NOW())
            ON CONFLICT (user_id, property_id) DO UPDATE
            SET user_notes = EXCLUDED.user_notes, saved_at = NOW()
        """, (user_id, property_id, notes))

        # Log as interaction
        cursor.execute("""
            INSERT INTO user_interactions
            (user_id, property_id, interaction_type, feedback_text, interaction_timestamp)
            VALUES (%s, %s, 'saved', %s, NOW())
        """, (user_id, property_id, notes))

        conn.commit()
        conn.close()
```

---

## RAG Pipeline Explanation

### 1. Ingestion Phase
```
PostgreSQL Database
       ↓
   SQL Query
       ↓
  Pandas DataFrame
       ↓
  Data Enrichment
  (risk scores, ratios)
       ↓
  Document Creation
  (structured text)
       ↓
  Text Chunking
  (500 char chunks)
       ↓
  Embedding Generation
  (384-dim vectors)
       ↓
  ChromaDB Storage
```

### 2. Query Phase
```
User Question
       ↓
  Query Embedding
  (same model as ingestion)
       ↓
  Vector Similarity Search
  (cosine similarity)
       ↓
  Top-K Retrieval
  (5 most relevant chunks)
       ↓
  Context Assembly
       ↓
  LLM Prompt Construction
  (context + question)
       ↓
  LLM Generation
  (llama3.2/mistral)
       ↓
  Answer + Sources
```

### 3. Embedding Process Details

```python
def understand_embeddings():
    """
    Demonstration of how embeddings work
    """
    from sentence_transformers import SentenceTransformer
    import numpy as np
    
    # Create embedding model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Example texts
    texts = [
        "Loan amount is $50,000 with 5% interest",
        "The borrower owes $50,000 at 5% rate",
        "Customer bought a car yesterday",
        "Interest rate on the loan is 5%"
    ]
    
    # Generate embeddings
    embeddings = model.encode(texts)
    
    # Calculate similarities
    from sklearn.metrics.pairwise import cosine_similarity
    similarities = cosine_similarity(embeddings)
    
    # Display similarity matrix
    for i, text1 in enumerate(texts):
        for j, text2 in enumerate(texts):
            if i < j:
                sim = similarities[i][j]
                print(f"Similarity: {sim:.3f}")
                print(f"  Text 1: {text1[:50]}...")
                print(f"  Text 2: {text2[:50]}...")
    
    # Result: Texts 1 and 2 will have high similarity (~0.9)
    # while Text 3 will have low similarity (~0.2) with others
```

---

## Troubleshooting Guide

### Common Issues and Solutions

#### 1. Database Connection Issues
```python
# Problem: Can't connect to atlantisdb
# Solution: Check container status
docker ps | grep atlantis

# If not running:
docker start atlantisdb

# Check logs:
docker logs atlantisdb

# Test connection:
psql -h localhost -p 5443 -U postgres -d postgres
```

#### 2. Ollama Issues
```bash
# Problem: Ollama not found
# Solution: Reinstall
curl -fsSL https://ollama.com/install.sh | sh

# Problem: Model not loading
# Solution: Check available memory
ollama run llama3.2 --verbose

# Problem: Slow performance
# Solution: Use smaller model
ollama pull phi-3
```

#### 3. Memory Issues
```python
# Problem: Out of memory during embedding
# Solution: Process in smaller batches

def create_embeddings_low_memory(documents, batch_size=10):
    """Process documents in small batches"""
    all_embeddings = []
    
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i+batch_size]
        batch_embeddings = embedding_model.encode(batch)
        all_embeddings.extend(batch_embeddings)
        
        # Clear memory
        import gc
        gc.collect()
    
    return all_embeddings
```

#### 4. Poor Query Results
```python
# Problem: Irrelevant answers
# Solutions:

# 1. Increase chunk overlap
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100  # Increased from 50
)

# 2. Retrieve more documents
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 10}  # Increased from 5
)

# 3. Use MMR for diversity
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 10, "fetch_k": 20}
)

# 4. Improve prompt
prompt = """
Given the loan records below, provide a detailed analysis.
Include specific numbers and calculations where relevant.
If the data doesn't contain the answer, say so.

Context: {context}
Question: {question}
"""
```

---

## Advanced Configurations

### 1. Multi-Model Setup
```python
class MultiModelRAG:
    """Use different models for different tasks"""
    
    def __init__(self):
        # Fast model for simple queries
        self.fast_llm = Ollama(model="phi-3")
        
        # Powerful model for complex analysis
        self.powerful_llm = Ollama(model="mistral")
        
        # Code model for SQL generation
        self.code_llm = Ollama(model="codellama")
    
    def route_query(self, query):
        """Route to appropriate model"""
        if "calculate" in query.lower() or "average" in query.lower():
            return self.powerful_llm
        elif "sql" in query.lower() or "query" in query.lower():
            return self.code_llm
        else:
            return self.fast_llm
```

### 2. Hybrid Search (Vector + Keyword)
```python
from langchain.retrievers import EnsembleRetriever
from langchain.retrievers import BM25Retriever

def create_hybrid_retriever(documents):
    """Combine vector and keyword search"""
    
    # Vector retriever
    vector_retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )
    
    # Keyword retriever (BM25)
    bm25_retriever = BM25Retriever.from_documents(documents)
    bm25_retriever.k = 5
    
    # Ensemble retriever
    ensemble_retriever = EnsembleRetriever(
        retrievers=[vector_retriever, bm25_retriever],
        weights=[0.5, 0.5]  # Equal weighting
    )
    
    return ensemble_retriever
```

### 3. Streaming Responses
```python
def stream_query(question):
    """Stream responses for better UX"""
    
    from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
    
    streaming_llm = Ollama(
        model="llama3.2",
        callbacks=[StreamingStdOutCallbackHandler()]
    )
    
    chain = RetrievalQA.from_chain_type(
        llm=streaming_llm,
        retriever=vectorstore.as_retriever()
    )
    
    # Response will stream to stdout
    chain.run(question)
```

### 4. Caching for Performance
```python
from functools import lru_cache
import hashlib

class CachedRAG:
    def __init__(self):
        self.cache = {}
    
    def get_cache_key(self, question):
        """Generate cache key from question"""
        return hashlib.md5(question.encode()).hexdigest()
    
    def query(self, question):
        """Query with caching"""
        cache_key = self.get_cache_key(question)
        
        # Check cache
        if cache_key in self.cache:
            print("Using cached result")
            return self.cache[cache_key]
        
        # Generate new answer
        result = self.qa_chain.run(question)
        
        # Store in cache
        self.cache[cache_key] = result
        
        return result
```

---

## Performance Optimization

### 1. Hardware Optimization

#### Apple Silicon (M1/M2/M3)
```bash
# Ensure Metal acceleration is enabled
CMAKE_ARGS="-DLLAMA_METAL=on" pip install llama-cpp-python

# Set environment variables
export OLLAMA_NUM_THREADS=8  # Number of CPU threads
export OLLAMA_GPU_LAYERS=32  # Layers to offload to GPU
```

#### Memory Management
```python
# Monitor memory usage
import psutil

def check_memory():
    """Monitor system memory"""
    memory = psutil.virtual_memory()
    print(f"Total: {memory.total / 1024**3:.1f} GB")
    print(f"Available: {memory.available / 1024**3:.1f} GB")
    print(f"Used: {memory.percent}%")
```

### 2. Model Optimization

#### Quantization Levels
```bash
# 4-bit quantization (fastest, lowest quality)
ollama pull llama3.2:3b-q4_0

# 8-bit quantization (balanced)
ollama pull llama3.2:3b-q8_0

# Full precision (slowest, best quality)
ollama pull llama3.2:3b-fp16
```

#### Context Window Management
```python
def optimize_context(documents, max_tokens=2000):
    """Limit context to fit model window"""
    
    # Estimate tokens (rough: 1 token ≈ 4 characters)
    total_chars = sum(len(doc.page_content) for doc in documents)
    estimated_tokens = total_chars / 4
    
    if estimated_tokens > max_tokens:
        # Truncate documents
        truncated_docs = []
        current_tokens = 0
        
        for doc in documents:
            doc_tokens = len(doc.page_content) / 4
            if current_tokens + doc_tokens <= max_tokens:
                truncated_docs.append(doc)
                current_tokens += doc_tokens
            else:
                # Truncate this document
                remaining_tokens = max_tokens - current_tokens
                remaining_chars = int(remaining_tokens * 4)
                truncated_content = doc.page_content[:remaining_chars]
                truncated_docs.append(
                    Document(
                        page_content=truncated_content,
                        metadata=doc.metadata
                    )
                )
                break
        
        return truncated_docs
    
    return documents
```

### 3. Batch Processing

```python
def batch_process_queries(queries, batch_size=5):
    """Process multiple queries efficiently"""
    
    results = []
    
    for i in range(0, len(queries), batch_size):
        batch = queries[i:i+batch_size]
        
        # Process batch in parallel
        from concurrent.futures import ThreadPoolExecutor
        
        with ThreadPoolExecutor(max_workers=batch_size) as executor:
            batch_results = list(executor.map(
                lambda q: qa_chain.run(q),
                batch
            ))
        
        results.extend(batch_results)
    
    return results
```

### 4. Indexing Optimization

```python
def optimize_vector_index():
    """Optimize ChromaDB for faster search"""
    
    # Create index with specific settings
    import chromadb
    from chromadb.config import Settings
    
    client = chromadb.Client(Settings(
        chroma_db_impl="duckdb+parquet",
        persist_directory="./optimized_vectorstore",
        anonymized_telemetry=False
    ))
    
    collection = client.create_collection(
        name="loans",
        metadata={"hnsw:space": "cosine"},  # Use cosine similarity
        embedding_function=embedding_function
    )
    
    # Add documents with IDs for faster updates
    collection.add(
        documents=[doc.page_content for doc in documents],
        metadatas=[doc.metadata for doc in documents],
        ids=[f"doc_{i}" for i in range(len(documents))]
    )
```

---

## Testing and Validation

### Unit Tests
```python
# test_rag.py
import unittest
from loan_rag_setup import LoanDataRAG

class TestLoanRAG(unittest.TestCase):
    
    def setUp(self):
        self.rag = LoanDataRAG()
    
    def test_database_connection(self):
        """Test database connectivity"""
        conn = self.rag.connect_to_db()
        self.assertIsNotNone(conn)
        conn.close()
    
    def test_document_creation(self):
        """Test document generation"""
        import pandas as pd
        
        # Sample data
        df = pd.DataFrame({
            'loan_id': ['L001'],
            'loan_amount': [50000],
            'interest_rate': [5.0],
            'loan_status': ['active']
        })
        
        docs = self.rag.create_documents_from_loans(df)
        self.assertEqual(len(docs), 1)
        self.assertIn('L001', docs[0].page_content)
    
    def test_embedding_generation(self):
        """Test embedding creation"""
        from langchain.schema import Document
        
        doc = Document(
            page_content="Test loan document",
            metadata={'test': True}
        )
        
        # This should not raise an error
        self.rag.create_vectorstore([doc])

if __name__ == '__main__':
    unittest.main()
```

### Integration Tests
```python
def test_end_to_end():
    """Test complete pipeline"""
    
    # Setup
    rag = LoanDataRAG()
    
    # Ingest
    rag.ingest_from_database()
    
    # Query
    test_queries = [
        "What is the total value of all loans?",
        "How many active loans are there?",
        "What is the average interest rate?"
    ]
    
    for query in test_queries:
        result = rag.query(query)
        print(f"Q: {query}")
        print(f"A: {result['answer'][:100]}...")
        assert result['answer'] is not None
        assert len(result['source_documents']) > 0
```

---

## Project File Structure

```
/Users/chungta/Desktop/LLM-Test/
│
├── COMPLETE_LLM_RAG_GUIDE.md          # This documentation
├── loan_rag_setup.py                  # Main RAG implementation
├── query_loans.py                     # Interactive query interface
├── requirements.txt                   # Python dependencies
├── .env                              # Database credentials (git-ignored)
├── test_connection.py                # Database connection test
├── test_rag.py                      # Unit tests
│
├── loan_vectorstore/                 # ChromaDB storage
│   ├── chroma.sqlite3               # Vector database
│   └── ...                          # Embedding files
│
├── logs/                            # Application logs
│   ├── ingestion.log               # Data ingestion logs
│   └── queries.log                 # Query logs
│
└── notebooks/                       # Jupyter notebooks for experimentation
    ├── explore_data.ipynb          # Data exploration
    └── test_models.ipynb           # Model testing
```

---

## Next Steps and Enhancements

### 1. Web Interface Integration

This section covers multiple approaches to building web interfaces for your Property Loan RAG system, from quick prototypes to production-ready applications.

---

## Option 1: Streamlit (Fastest - Recommended for Prototyping)

**Best for**: Quick demos, internal tools, data science teams

**Pros**: Minimal code, auto-refresh, built-in widgets, easy deployment
**Cons**: Less customization, Python-only

### Installation
```bash
pip install streamlit==1.31.0
pip install streamlit-chat==0.1.1
```

### Complete Implementation: `app_streamlit.py`

```python
import streamlit as st
import os
from dotenv import load_dotenv
from loan_rag_setup import LoanPropertyRAG
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Property Loan Assistant",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .property-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .metric-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'rag' not in st.session_state:
    with st.spinner("🔄 Loading RAG system..."):
        load_dotenv()
        st.session_state.rag = LoanPropertyRAG()
        st.session_state.rag.load_vectorstore()
        st.session_state.rag.create_qa_chain()
        st.session_state.messages = []
        st.session_state.property_stats = None

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/300x100.png?text=Property+Loan+RAG", use_column_width=True)
    st.header("⚙️ Settings")

    # Model selection
    model_choice = st.selectbox(
        "OpenAI Model",
        ["gpt-3.5-turbo", "gpt-4-turbo-preview", "gpt-4"],
        help="GPT-4 is more accurate but costs more"
    )

    # Search parameters
    st.subheader("Search Settings")
    num_results = st.slider("Documents to retrieve", 3, 10, 5)
    temperature = st.slider("Response creativity", 0.0, 1.0, 0.7, 0.1)

    # Quick stats
    st.subheader("📊 Database Stats")
    if st.button("Refresh Stats"):
        with st.spinner("Loading..."):
            conn = st.session_state.rag.connect_to_db()
            cursor = conn.cursor()

            # Get stats
            cursor.execute("SELECT COUNT(*) FROM loans")
            total_loans = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM properties")
            total_properties = cursor.fetchone()[0]

            cursor.execute("SELECT AVG(bedrooms) FROM properties")
            avg_bedrooms = cursor.fetchone()[0]

            conn.close()

            st.metric("Total Loans", f"{total_loans:,}")
            st.metric("Total Properties", f"{total_properties:,}")
            st.metric("Avg Bedrooms", f"{avg_bedrooms:.1f}")

    # Example queries
    st.subheader("💡 Example Queries")
    example_queries = [
        "Show me 3-bedroom properties",
        "What's the average loan amount?",
        "Properties with 10+ family members space",
        "High-risk loans in California",
        "Best properties for large families"
    ]

    for query in example_queries:
        if st.button(query, key=f"example_{query}"):
            st.session_state.messages.append({"role": "user", "content": query})
            st.rerun()

# Main content
st.markdown('<h1 class="main-header">🏠 Property Loan Assistant</h1>', unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "🔍 Property Search", "📊 Analytics", "ℹ️ About"])

with tab1:
    st.subheader("Ask questions about properties and loans")

    # Chat container
    chat_container = st.container()

    # Display chat history
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

                # Show sources if available
                if message["role"] == "assistant" and "sources" in message:
                    with st.expander("📚 View Sources"):
                        for i, source in enumerate(message["sources"], 1):
                            st.markdown(f"""
                            **Source {i}:**
                            - Loan ID: {source.get('loan_id', 'N/A')}
                            - Address: {source.get('property_address', 'N/A')}
                            - Bedrooms: {source.get('bedrooms', 'N/A')}
                            """)

    # Chat input
    if prompt := st.chat_input("Ask about properties, loans, or recommendations..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    result = st.session_state.rag.query(prompt)
                    response = result['answer']
                    sources = [doc.metadata for doc in result['source_documents'][:3]]

                    st.markdown(response)

                    # Add to message history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "sources": sources
                    })

                except Exception as e:
                    error_msg = f"❌ Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg
                    })

with tab2:
    st.subheader("🔍 Advanced Property Search")

    col1, col2, col3 = st.columns(3)

    with col1:
        min_bedrooms = st.number_input("Min Bedrooms", 0, 10, 0)
        max_price = st.number_input("Max Loan Amount ($)", 0, 2000000, 1000000, 50000)

    with col2:
        property_type = st.selectbox("Property Type", ["All", "Single-family", "Condo", "Townhouse", "Multi-family"])
        state = st.text_input("State", "")

    with col3:
        min_sqft = st.number_input("Min Sq Ft", 0, 10000, 0, 100)
        loan_status = st.selectbox("Loan Status", ["All", "Active", "Paid Off", "Defaulted"])

    if st.button("🔍 Search Properties", type="primary"):
        with st.spinner("Searching..."):
            # Build search query
            filters = []
            if min_bedrooms > 0:
                filters.append(f"at least {min_bedrooms} bedrooms")
            if property_type != "All":
                filters.append(f"property type is {property_type}")
            if state:
                filters.append(f"in {state}")
            if min_sqft > 0:
                filters.append(f"at least {min_sqft} square feet")
            if loan_status != "All":
                filters.append(f"loan status is {loan_status}")

            search_query = f"Show me properties with {', '.join(filters)}"

            # Execute search
            result = st.session_state.rag.query(search_query)

            st.success("Search Results:")
            st.markdown(result['answer'])

            # Display property cards
            for doc in result['source_documents'][:5]:
                metadata = doc.metadata
                with st.container():
                    st.markdown(f"""
                    <div class="property-card">
                        <h3>🏠 {metadata.get('property_address', 'Address N/A')}</h3>
                        <div style="display: flex; justify-content: space-between;">
                            <div>
                                <p><strong>Bedrooms:</strong> {metadata.get('bedrooms', 'N/A')}</p>
                                <p><strong>Bathrooms:</strong> {metadata.get('bathrooms', 'N/A')}</p>
                                <p><strong>Sq Ft:</strong> {metadata.get('square_footage', 'N/A'):,}</p>
                            </div>
                            <div>
                                <p><strong>Loan Amount:</strong> ${metadata.get('loan_amount', 0):,.2f}</p>
                                <p><strong>Property Value:</strong> ${metadata.get('property_value', 0):,.2f}</p>
                                <p><strong>Type:</strong> {metadata.get('property_type', 'N/A')}</p>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

with tab3:
    st.subheader("📊 Portfolio Analytics")

    if st.button("Generate Analytics Report"):
        with st.spinner("Analyzing portfolio..."):
            # Query analytics
            analytics_queries = [
                "What is the total portfolio value?",
                "What's the average property size?",
                "How many properties by bedroom count?",
                "What's the average loan-to-value ratio?"
            ]

            for query in analytics_queries:
                result = st.session_state.rag.query(query)
                st.markdown(f"**{query}**")
                st.info(result['answer'])
                st.divider()

with tab4:
    st.subheader("ℹ️ About This System")
    st.markdown("""
    ### Property Loan RAG Assistant

    This system uses:
    - **OpenAI GPT models** for natural language understanding
    - **ChromaDB** for vector similarity search
    - **PostgreSQL (loandb)** for structured data storage
    - **LangChain** for RAG orchestration

    #### Capabilities:
    - ✅ Natural language queries about properties and loans
    - ✅ Property recommendations based on family size
    - ✅ Risk assessment and portfolio analytics
    - ✅ Contextual answers with source citations

    #### Example Questions:
    - "Show me 4-bedroom properties under $500K"
    - "I have 10 family members, which properties fit?"
    - "What's the default rate in California?"
    - "Compare properties by loan-to-value ratio"
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>Property Loan RAG System | "
    "Powered by OpenAI & LangChain</div>",
    unsafe_allow_html=True
)

# Run the app:
# streamlit run app_streamlit.py
```

### Running Streamlit App
```bash
# Local development
streamlit run app_streamlit.py

# Specify port
streamlit run app_streamlit.py --server.port 8501

# Make accessible on network
streamlit run app_streamlit.py --server.address 0.0.0.0
```

---

## Option 2: FastAPI REST API (Production-Ready Backend)

**Best for**: Production applications, mobile apps, microservices architecture

**Pros**: High performance, async support, auto API docs, type safety
**Cons**: Requires separate frontend, more code

### Installation
```bash
pip install fastapi==0.109.0
pip install uvicorn[standard]==0.27.0
pip install pydantic==2.6.0
pip install python-multipart==0.0.6
```

### Complete Implementation: `app_fastapi.py`

```python
from fastapi import FastAPI, HTTPException, Depends, Security
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uvicorn
from dotenv import load_dotenv
import os
from loan_rag_setup import LoanPropertyRAG
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Property Loan RAG API",
    description="REST API for property loan queries using RAG",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Global RAG instance
rag_instance = None

# Pydantic models
class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=500, description="User question")
    num_results: int = Field(5, ge=1, le=10, description="Number of results to retrieve")
    temperature: float = Field(0.7, ge=0.0, le=1.0, description="LLM temperature")

    class Config:
        json_schema_extra = {
            "example": {
                "question": "Show me 3-bedroom properties under $500K",
                "num_results": 5,
                "temperature": 0.7
            }
        }

class SourceDocument(BaseModel):
    loan_id: Optional[str] = None
    property_address: Optional[str] = None
    bedrooms: Optional[int] = None
    bathrooms: Optional[float] = None
    square_footage: Optional[int] = None
    property_value: Optional[float] = None
    loan_amount: Optional[float] = None

class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceDocument]
    processing_time: float
    timestamp: str

class PropertySearchRequest(BaseModel):
    min_bedrooms: Optional[int] = Field(None, ge=0, le=20)
    max_bedrooms: Optional[int] = Field(None, ge=0, le=20)
    min_price: Optional[float] = Field(None, ge=0)
    max_price: Optional[float] = Field(None, ge=0)
    property_type: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    min_sqft: Optional[int] = Field(None, ge=0)

class HealthResponse(BaseModel):
    status: str
    version: str
    rag_loaded: bool
    timestamp: str

class StatsResponse(BaseModel):
    total_loans: int
    total_properties: int
    avg_loan_amount: float
    avg_property_value: float
    avg_bedrooms: float

# Dependency to get RAG instance
def get_rag():
    global rag_instance
    if rag_instance is None:
        raise HTTPException(status_code=503, detail="RAG system not initialized")
    return rag_instance

# Optional: Simple API key authentication
def verify_api_key(credentials: HTTPAuthorizationCredentials = Security(security)):
    """Verify API key (optional)"""
    expected_key = os.getenv("API_KEY", "dev-key-123")
    if credentials.credentials != expected_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return credentials.credentials

# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize RAG system on startup"""
    global rag_instance
    try:
        logger.info("Initializing RAG system...")
        rag_instance = LoanPropertyRAG()
        rag_instance.load_vectorstore()
        rag_instance.create_qa_chain()
        logger.info("✓ RAG system initialized successfully")
    except Exception as e:
        logger.error(f"✗ Failed to initialize RAG system: {e}")
        rag_instance = None

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down API...")

# Health check endpoint
@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """Check API health status"""
    return HealthResponse(
        status="healthy" if rag_instance else "degraded",
        version="1.0.0",
        rag_loaded=rag_instance is not None,
        timestamp=datetime.now().isoformat()
    )

# Main query endpoint
@app.post("/query", response_model=QueryResponse, tags=["Query"])
async def query_properties(
    request: QueryRequest,
    rag: LoanPropertyRAG = Depends(get_rag)
    # Uncomment to enable API key auth:
    # api_key: str = Depends(verify_api_key)
):
    """
    Query the RAG system with natural language

    Example questions:
    - "Show me 3-bedroom properties"
    - "What's the average loan amount?"
    - "I have 10 family members, which properties fit?"
    """
    try:
        start_time = datetime.now()

        # Execute query
        result = rag.query(request.question)

        # Extract sources
        sources = [
            SourceDocument(**doc.metadata)
            for doc in result.get('source_documents', [])[:request.num_results]
        ]

        processing_time = (datetime.now() - start_time).total_seconds()

        return QueryResponse(
            answer=result['answer'],
            sources=sources,
            processing_time=processing_time,
            timestamp=datetime.now().isoformat()
        )

    except Exception as e:
        logger.error(f"Query error: {e}")
        raise HTTPException(status_code=500, detail=f"Query failed: {str(e)}")

# Property search endpoint
@app.post("/search", response_model=QueryResponse, tags=["Search"])
async def search_properties(
    request: PropertySearchRequest,
    rag: LoanPropertyRAG = Depends(get_rag)
):
    """
    Search properties with structured filters
    """
    try:
        # Build natural language query from filters
        filters = []

        if request.min_bedrooms:
            filters.append(f"at least {request.min_bedrooms} bedrooms")
        if request.max_bedrooms:
            filters.append(f"no more than {request.max_bedrooms} bedrooms")
        if request.min_price:
            filters.append(f"loan amount above ${request.min_price:,.0f}")
        if request.max_price:
            filters.append(f"loan amount below ${request.max_price:,.0f}")
        if request.property_type:
            filters.append(f"property type is {request.property_type}")
        if request.state:
            filters.append(f"in {request.state}")
        if request.city:
            filters.append(f"in {request.city}")
        if request.min_sqft:
            filters.append(f"at least {request.min_sqft:,} square feet")

        if not filters:
            raise HTTPException(status_code=400, detail="At least one filter required")

        query = f"Show me properties with {', '.join(filters)}"

        start_time = datetime.now()
        result = rag.query(query)
        processing_time = (datetime.now() - start_time).total_seconds()

        sources = [
            SourceDocument(**doc.metadata)
            for doc in result.get('source_documents', [])[:5]
        ]

        return QueryResponse(
            answer=result['answer'],
            sources=sources,
            processing_time=processing_time,
            timestamp=datetime.now().isoformat()
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Search error: {e}")
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

# Statistics endpoint
@app.get("/stats", response_model=StatsResponse, tags=["Analytics"])
async def get_statistics(rag: LoanPropertyRAG = Depends(get_rag)):
    """
    Get portfolio statistics
    """
    try:
        conn = rag.connect_to_db()
        cursor = conn.cursor()

        # Get statistics
        cursor.execute("""
            SELECT
                COUNT(DISTINCT l.loan_id) as total_loans,
                COUNT(DISTINCT p.property_id) as total_properties,
                AVG(l.loan_amount) as avg_loan_amount,
                AVG(p.property_value) as avg_property_value,
                AVG(p.bedrooms) as avg_bedrooms
            FROM loans l
            LEFT JOIN properties p ON l.loan_id = p.loan_id
        """)

        row = cursor.fetchone()
        conn.close()

        return StatsResponse(
            total_loans=row[0] or 0,
            total_properties=row[1] or 0,
            avg_loan_amount=float(row[2] or 0),
            avg_property_value=float(row[3] or 0),
            avg_bedrooms=float(row[4] or 0)
        )

    except Exception as e:
        logger.error(f"Stats error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")

# Recommendation endpoint
@app.get("/recommend/{family_size}", response_model=QueryResponse, tags=["Recommendations"])
async def recommend_properties(
    family_size: int = Field(..., ge=1, le=50, description="Number of family members"),
    rag: LoanPropertyRAG = Depends(get_rag)
):
    """
    Get property recommendations based on family size
    """
    try:
        query = f"I have {family_size} family members. Which properties would you recommend and why?"

        start_time = datetime.now()
        result = rag.query(query)
        processing_time = (datetime.now() - start_time).total_seconds()

        sources = [
            SourceDocument(**doc.metadata)
            for doc in result.get('source_documents', [])[:5]
        ]

        return QueryResponse(
            answer=result['answer'],
            sources=sources,
            processing_time=processing_time,
            timestamp=datetime.now().isoformat()
        )

    except Exception as e:
        logger.error(f"Recommendation error: {e}")
        raise HTTPException(status_code=500, detail=f"Recommendation failed: {str(e)}")

# Root endpoint
@app.get("/", tags=["System"])
async def root():
    """API welcome message"""
    return {
        "message": "Property Loan RAG API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

# Run the application
if __name__ == "__main__":
    uvicorn.run(
        "app_fastapi:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes (dev only)
        log_level="info"
    )
```

### Running FastAPI App
```bash
# Development with auto-reload
uvicorn app_fastapi:app --reload --host 0.0.0.0 --port 8000

# Production
uvicorn app_fastapi:app --host 0.0.0.0 --port 8000 --workers 4

# With Gunicorn (production)
gunicorn app_fastapi:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### API Documentation
Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Testing API with cURL
```bash
# Health check
curl http://localhost:8000/health

# Query endpoint
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Show me 3-bedroom properties under $500K",
    "num_results": 5,
    "temperature": 0.7
  }'

# Search endpoint
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{
    "min_bedrooms": 3,
    "max_price": 500000,
    "state": "California"
  }'

# Get statistics
curl http://localhost:8000/stats

# Get recommendations
curl http://localhost:8000/recommend/10
```

### Testing API with Python
```python
import requests

BASE_URL = "http://localhost:8000"

# Query
response = requests.post(
    f"{BASE_URL}/query",
    json={
        "question": "I have 10 family members, which properties fit?",
        "num_results": 5
    }
)
result = response.json()
print(f"Answer: {result['answer']}")
print(f"Processing time: {result['processing_time']}s")

# Search
response = requests.post(
    f"{BASE_URL}/search",
    json={
        "min_bedrooms": 4,
        "max_price": 600000,
        "property_type": "Single-family"
    }
)
```

---

## Option 3: React Frontend + FastAPI Backend (Production Full-Stack)

**Best for**: Modern web applications, best user experience, full customization

**Pros**: Complete control, modern UX, mobile-responsive, professional
**Cons**: Requires JavaScript knowledge, more complex setup

### Frontend Setup

```bash
# Create React app with TypeScript
npx create-react-app property-loan-rag --template typescript
cd property-loan-rag

# Install dependencies
npm install axios react-query @tanstack/react-query
npm install @chakra-ui/react @emotion/react @emotion/styled framer-motion
npm install react-markdown recharts
```

### Complete React Implementation: `src/App.tsx`

```typescript
import React, { useState } from 'react';
import {
  ChakraProvider,
  Box,
  VStack,
  HStack,
  Input,
  Button,
  Text,
  Container,
  Heading,
  Spinner,
  Card,
  CardBody,
  Badge,
  Tabs,
  TabList,
  TabPanels,
  Tab,
  TabPanel,
  useToast,
  Stat,
  StatLabel,
  StatNumber,
  StatHelpText,
  Grid,
  GridItem,
  Accordion,
  AccordionItem,
  AccordionButton,
  AccordionPanel,
  AccordionIcon,
} from '@chakra-ui/react';
import axios from 'axios';
import { useQuery, useMutation, QueryClient, QueryClientProvider } from '@tanstack/react-query';

const queryClient = new QueryClient();

// API Configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Types
interface Source {
  loan_id?: string;
  property_address?: string;
  bedrooms?: number;
  bathrooms?: number;
  square_footage?: number;
  property_value?: number;
  loan_amount?: number;
}

interface QueryResponse {
  answer: string;
  sources: Source[];
  processing_time: number;
  timestamp: string;
}

interface Stats {
  total_loans: number;
  total_properties: number;
  avg_loan_amount: number;
  avg_property_value: number;
  avg_bedrooms: number;
}

// API Functions
const api = {
  query: async (question: string): Promise<QueryResponse> => {
    const response = await axios.post(`${API_BASE_URL}/query`, {
      question,
      num_results: 5,
      temperature: 0.7,
    });
    return response.data;
  },

  search: async (filters: any): Promise<QueryResponse> => {
    const response = await axios.post(`${API_BASE_URL}/search`, filters);
    return response.data;
  },

  getStats: async (): Promise<Stats> => {
    const response = await axios.get(`${API_BASE_URL}/stats`);
    return response.data;
  },

  recommend: async (familySize: number): Promise<QueryResponse> => {
    const response = await axios.get(`${API_BASE_URL}/recommend/${familySize}`);
    return response.data;
  },
};

// Chat Component
const ChatInterface: React.FC = () => {
  const [messages, setMessages] = useState<Array<{ role: string; content: string; sources?: Source[] }>>([]);
  const [input, setInput] = useState('');
  const toast = useToast();

  const queryMutation = useMutation({
    mutationFn: api.query,
    onSuccess: (data) => {
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: data.answer, sources: data.sources },
      ]);
      toast({
        title: 'Query completed',
        description: `Processed in ${data.processing_time.toFixed(2)}s`,
        status: 'success',
        duration: 3000,
      });
    },
    onError: () => {
      toast({
        title: 'Query failed',
        description: 'Please try again',
        status: 'error',
        duration: 5000,
      });
    },
  });

  const handleSubmit = () => {
    if (!input.trim()) return;

    setMessages((prev) => [...prev, { role: 'user', content: input }]);
    queryMutation.mutate(input);
    setInput('');
  };

  const exampleQueries = [
    'Show me 3-bedroom properties',
    'What\'s the average loan amount?',
    'Properties for 10 family members',
    'High-risk loans in California',
  ];

  return (
    <VStack spacing={4} align="stretch" height="600px">
      {/* Example Queries */}
      <HStack spacing={2} wrap="wrap">
        {exampleQueries.map((query) => (
          <Button
            key={query}
            size="sm"
            variant="outline"
            onClick={() => {
              setInput(query);
            }}
          >
            {query}
          </Button>
        ))}
      </HStack>

      {/* Messages */}
      <Box
        flex={1}
        overflowY="auto"
        border="1px"
        borderColor="gray.200"
        borderRadius="md"
        p={4}
        bg="gray.50"
      >
        {messages.length === 0 ? (
          <Text color="gray.500" textAlign="center" mt={10}>
            Ask a question about properties and loans...
          </Text>
        ) : (
          <VStack spacing={4} align="stretch">
            {messages.map((msg, idx) => (
              <Box key={idx}>
                <HStack>
                  <Badge colorScheme={msg.role === 'user' ? 'blue' : 'green'}>
                    {msg.role === 'user' ? 'You' : 'Assistant'}
                  </Badge>
                </HStack>
                <Card mt={2}>
                  <CardBody>
                    <Text>{msg.content}</Text>
                    {msg.sources && msg.sources.length > 0 && (
                      <Accordion allowToggle mt={4}>
                        <AccordionItem>
                          <AccordionButton>
                            <Box flex="1" textAlign="left">
                              View Sources ({msg.sources.length})
                            </Box>
                            <AccordionIcon />
                          </AccordionButton>
                          <AccordionPanel>
                            <VStack align="stretch" spacing={2}>
                              {msg.sources.map((source, sidx) => (
                                <Box key={sidx} p={2} bg="gray.100" borderRadius="md">
                                  <Text fontSize="sm">
                                    <strong>Loan:</strong> {source.loan_id || 'N/A'} |{' '}
                                    <strong>Address:</strong> {source.property_address || 'N/A'}
                                  </Text>
                                  <Text fontSize="sm">
                                    <strong>Bedrooms:</strong> {source.bedrooms || 'N/A'} |{' '}
                                    <strong>Bathrooms:</strong> {source.bathrooms || 'N/A'} |{' '}
                                    <strong>Sq Ft:</strong> {source.square_footage?.toLocaleString() || 'N/A'}
                                  </Text>
                                </Box>
                              ))}
                            </VStack>
                          </AccordionPanel>
                        </AccordionItem>
                      </Accordion>
                    )}
                  </CardBody>
                </Card>
              </Box>
            ))}
          </VStack>
        )}
        {queryMutation.isPending && (
          <HStack mt={4}>
            <Spinner size="sm" />
            <Text>Thinking...</Text>
          </HStack>
        )}
      </Box>

      {/* Input */}
      <HStack>
        <Input
          placeholder="Ask about properties, loans, or recommendations..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSubmit()}
        />
        <Button
          colorScheme="blue"
          onClick={handleSubmit}
          isLoading={queryMutation.isPending}
        >
          Send
        </Button>
      </HStack>
    </VStack>
  );
};

// Property Search Component
const PropertySearch: React.FC = () => {
  const [filters, setFilters] = useState({
    min_bedrooms: '',
    max_price: '',
    property_type: '',
    state: '',
  });
  const toast = useToast();

  const searchMutation = useMutation({
    mutationFn: api.search,
    onError: () => {
      toast({
        title: 'Search failed',
        status: 'error',
        duration: 5000,
      });
    },
  });

  const handleSearch = () => {
    const cleanFilters = Object.fromEntries(
      Object.entries(filters).filter(([_, v]) => v !== '')
    );
    searchMutation.mutate(cleanFilters);
  };

  return (
    <VStack spacing={4} align="stretch">
      <Grid templateColumns="repeat(2, 1fr)" gap={4}>
        <Input
          placeholder="Min Bedrooms"
          type="number"
          value={filters.min_bedrooms}
          onChange={(e) => setFilters({ ...filters, min_bedrooms: e.target.value })}
        />
        <Input
          placeholder="Max Price"
          type="number"
          value={filters.max_price}
          onChange={(e) => setFilters({ ...filters, max_price: e.target.value })}
        />
        <Input
          placeholder="Property Type"
          value={filters.property_type}
          onChange={(e) => setFilters({ ...filters, property_type: e.target.value })}
        />
        <Input
          placeholder="State"
          value={filters.state}
          onChange={(e) => setFilters({ ...filters, state: e.target.value })}
        />
      </Grid>
      <Button colorScheme="blue" onClick={handleSearch} isLoading={searchMutation.isPending}>
        Search Properties
      </Button>

      {searchMutation.data && (
        <Card>
          <CardBody>
            <Text mb={4}>{searchMutation.data.answer}</Text>
            <VStack align="stretch" spacing={3}>
              {searchMutation.data.sources.map((source, idx) => (
                <Box key={idx} p={4} border="1px" borderColor="gray.200" borderRadius="md">
                  <Heading size="sm">{source.property_address}</Heading>
                  <HStack mt={2} spacing={4}>
                    <Text>🛏️ {source.bedrooms} bed</Text>
                    <Text>🚿 {source.bathrooms} bath</Text>
                    <Text>📐 {source.square_footage?.toLocaleString()} sq ft</Text>
                  </HStack>
                  <HStack mt={2}>
                    <Text fontWeight="bold">
                      ${source.property_value?.toLocaleString()}
                    </Text>
                    <Text color="gray.500">
                      Loan: ${source.loan_amount?.toLocaleString()}
                    </Text>
                  </HStack>
                </Box>
              ))}
            </VStack>
          </CardBody>
        </Card>
      )}
    </VStack>
  );
};

// Stats Dashboard Component
const StatsDashboard: React.FC = () => {
  const { data, isLoading } = useQuery({
    queryKey: ['stats'],
    queryFn: api.getStats,
  });

  if (isLoading) return <Spinner />;

  return (
    <Grid templateColumns="repeat(3, 1fr)" gap={6}>
      <GridItem>
        <Stat>
          <StatLabel>Total Loans</StatLabel>
          <StatNumber>{data?.total_loans.toLocaleString()}</StatNumber>
        </Stat>
      </GridItem>
      <GridItem>
        <Stat>
          <StatLabel>Total Properties</StatLabel>
          <StatNumber>{data?.total_properties.toLocaleString()}</StatNumber>
        </Stat>
      </GridItem>
      <GridItem>
        <Stat>
          <StatLabel>Avg Loan Amount</StatLabel>
          <StatNumber>${data?.avg_loan_amount.toLocaleString(undefined, { maximumFractionDigits: 0 })}</StatNumber>
        </Stat>
      </GridItem>
      <GridItem>
        <Stat>
          <StatLabel>Avg Property Value</StatLabel>
          <StatNumber>${data?.avg_property_value.toLocaleString(undefined, { maximumFractionDigits: 0 })}</StatNumber>
        </Stat>
      </GridItem>
      <GridItem>
        <Stat>
          <StatLabel>Avg Bedrooms</StatLabel>
          <StatNumber>{data?.avg_bedrooms.toFixed(1)}</StatNumber>
        </Stat>
      </GridItem>
    </Grid>
  );
};

// Main App Component
const AppContent: React.FC = () => {
  return (
    <Container maxW="container.xl" py={8}>
      <VStack spacing={8}>
        <Heading size="2xl" textAlign="center">
          🏠 Property Loan Assistant
        </Heading>
        <Text color="gray.600" textAlign="center">
          AI-powered property search and loan analysis
        </Text>

        <Tabs width="100%" colorScheme="blue">
          <TabList>
            <Tab>💬 Chat</Tab>
            <Tab>🔍 Search</Tab>
            <Tab>📊 Analytics</Tab>
          </TabList>

          <TabPanels>
            <TabPanel>
              <ChatInterface />
            </TabPanel>
            <TabPanel>
              <PropertySearch />
            </TabPanel>
            <TabPanel>
              <StatsDashboard />
            </TabPanel>
          </TabPanels>
        </Tabs>
      </VStack>
    </Container>
  );
};

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <ChakraProvider>
        <AppContent />
      </ChakraProvider>
    </QueryClientProvider>
  );
}

export default App;
```

### Environment Configuration: `.env`

```bash
REACT_APP_API_URL=http://localhost:8000
```

### Running the React App

```bash
# Development
npm start

# Production build
npm run build

# Serve production build
npm install -g serve
serve -s build -p 3000
```

---

## Deployment Options

### Option 1: Docker Compose (Recommended)

**Complete `docker-compose.yml`:**

```yaml
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15
    container_name: loandb
    environment:
      POSTGRES_DB: loandb
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  # FastAPI Backend
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: property-loan-api
    environment:
      DB_HOST: postgres
      DB_PORT: 5432
      DB_NAME: loandb
      DB_USER: postgres
      DB_PASSWORD: ${DB_PASSWORD}
      OPENAI_API_KEY: ${OPENAI_API_KEY}
      OPENAI_MODEL: gpt-3.5-turbo
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
    volumes:
      - ./loan_vectorstore:/app/loan_vectorstore
    command: uvicorn app_fastapi:app --host 0.0.0.0 --port 8000

  # React Frontend
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: property-loan-frontend
    environment:
      REACT_APP_API_URL: http://localhost:8000
    ports:
      - "3000:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

**Backend Dockerfile:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app_fastapi:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Frontend Dockerfile:**

```dockerfile
# Build stage
FROM node:18-alpine AS build

WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage
FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**Deploy with Docker:**

```bash
# Create .env file
echo "DB_PASSWORD=your_password" > .env
echo "OPENAI_API_KEY=sk-your-key" >> .env

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

### Option 2: Cloud Deployment

#### **AWS Deployment**

```bash
# Install AWS CLI and EB CLI
pip install awsebcli

# Initialize Elastic Beanstalk
eb init -p python-3.11 property-loan-rag --region us-east-1

# Create environment
eb create property-loan-prod

# Deploy
eb deploy

# Set environment variables
eb setenv OPENAI_API_KEY=sk-your-key DB_HOST=your-rds-endpoint
```

#### **Google Cloud Run**

```bash
# Build and push container
gcloud builds submit --tag gcr.io/PROJECT_ID/property-loan-api

# Deploy
gcloud run deploy property-loan-api \
  --image gcr.io/PROJECT_ID/property-loan-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars OPENAI_API_KEY=sk-your-key
```

#### **Heroku**

```bash
# Login and create app
heroku login
heroku create property-loan-rag

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set OPENAI_API_KEY=sk-your-key

# Deploy
git push heroku main
```

---

### Option 3: Streamlit Cloud (Easiest)

```bash
# 1. Push code to GitHub
# 2. Go to share.streamlit.io
# 3. Connect GitHub repo
# 4. Add secrets in Settings:
#    - OPENAI_API_KEY
#    - DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
# 5. Deploy!
```

---

## Security Best Practices

### 1. API Security

```python
# app_fastapi.py - Add authentication
from fastapi import Security, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    """Verify JWT token"""
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/query")
async def query(request: QueryRequest, user=Depends(verify_token)):
    # Only authenticated users can query
    ...
```

### 2. Rate Limiting

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/query")
@limiter.limit("10/minute")  # 10 requests per minute
async def query(request: QueryRequest):
    ...
```

### 3. Environment Variables

```python
# Never hardcode secrets
# .env file (add to .gitignore)
OPENAI_API_KEY=sk-xxx
DB_PASSWORD=xxx
SECRET_KEY=xxx
API_KEY=xxx

# Load in code
from dotenv import load_dotenv
load_dotenv()
```

### 4. CORS Configuration

```python
# Production CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://yourdomain.com",
        "https://www.yourdomain.com"
    ],  # Specific origins only
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### 5. Input Validation

```python
from pydantic import BaseModel, Field, validator

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=500)

    @validator('question')
    def sanitize_question(cls, v):
        # Remove potential SQL injection
        forbidden = ['DROP', 'DELETE', 'UPDATE', 'INSERT']
        if any(word in v.upper() for word in forbidden):
            raise ValueError('Invalid query')
        return v
```

---

### 2. Real-time Updates
```python
# Watch for database changes
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class DatabaseWatcher:
    def __init__(self, rag_instance):
        self.rag = rag_instance
    
    def check_for_updates(self):
        """Periodically check for new data"""
        while True:
            time.sleep(3600)  # Check every hour
            
            # Get latest record count
            conn = self.rag.connect_to_db()
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM loans")
            new_count = cursor.fetchone()[0]
            
            if new_count > self.last_count:
                print(f"New loans detected: {new_count - self.last_count}")
                self.rag.ingest_from_database()
                self.last_count = new_count
            
            conn.close()
```

### 3. Analytics Dashboard
```python
# Create analytics with Plotly
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_loan_dashboard(df):
    """Create interactive dashboard"""
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Loan Distribution', 'Status Breakdown', 
                       'Risk Analysis', 'Payment Performance')
    )
    
    # Loan distribution
    fig.add_trace(
        go.Histogram(x=df['loan_amount'], name='Loan Amounts'),
        row=1, col=1
    )
    
    # Status breakdown
    status_counts = df['loan_status'].value_counts()
    fig.add_trace(
        go.Pie(labels=status_counts.index, values=status_counts.values),
        row=1, col=2
    )
    
    # Risk analysis
    fig.add_trace(
        go.Scatter(x=df['credit_score'], y=df['loan_amount'], 
                  mode='markers', name='Risk Profile'),
        row=2, col=1
    )
    
    # Payment performance
    payment_data = df.groupby('payment_status').size()
    fig.add_trace(
        go.Bar(x=payment_data.index, y=payment_data.values),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=False)
    fig.show()
```

---

## Conclusion

This comprehensive system provides:
1. **Local LLM execution** with Ollama
2. **Database integration** with PostgreSQL
3. **RAG capabilities** for context-aware answers
4. **Scalable architecture** for large datasets
5. **Customizable components** for specific needs

The system transforms your structured loan data into a natural language queryable knowledge base, enabling sophisticated analysis and insights without sending data to external services.

For questions or issues, refer to the troubleshooting section or experiment with the provided code examples.