#!/bin/bash
# ============================================================
# Quick Setup Script for New Machine
# ============================================================
# Run this script after transferring the project to set up everything
#
# Usage: bash setup_new_machine.sh
# ============================================================

set -e  # Exit on error

echo "============================================================"
echo "Property Loan RAG - New Machine Setup"
echo "============================================================"
echo ""

# Check prerequisites
echo "Checking prerequisites..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "   Install from: https://www.python.org/downloads/"
    exit 1
fi
echo "✓ Python 3: $(python3 --version)"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed"
    echo "   Install from: https://www.docker.com/products/docker-desktop/"
    exit 1
fi
echo "✓ Docker: $(docker --version)"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed"
    echo "   Install from: https://nodejs.org/"
    exit 1
fi
echo "✓ Node.js: $(node --version)"

echo ""
echo "============================================================"
echo "Step 1: Environment Variables"
echo "============================================================"

if [ -f .env ]; then
    echo "⚠️  .env file already exists"
    read -p "Do you want to overwrite it? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Skipping .env creation"
    else
        create_env=true
    fi
else
    create_env=true
fi

if [ "$create_env" = true ]; then
    echo "Creating .env file..."
    cat > .env << 'EOF'
# Database Configuration
DB_HOST=localhost
DB_PORT=5470
DB_NAME=loandb
DB_USER=postgres
DB_PASSWORD=postgres

# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
EOF
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your OpenAI API key!"
    echo "   Get your key from: https://platform.openai.com/api-keys"
    echo ""
    read -p "Press Enter when you've added your API key..."
fi

echo ""
echo "============================================================"
echo "Step 2: Starting Database"
echo "============================================================"

echo "Starting PostgreSQL with Docker..."
docker-compose up -d

echo "Waiting for database to initialize (10 seconds)..."
sleep 10

echo "Creating database schema..."
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql

echo "✓ Database ready"

echo ""
echo "============================================================"
echo "Step 3: Python Environment"
echo "============================================================"

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip --quiet

echo "Installing Python dependencies..."
pip install -r requirements.txt --quiet
pip install -r requirements_data.txt --quiet

echo "✓ Python environment ready"

echo ""
echo "============================================================"
echo "Step 4: Generating Test Data"
echo "============================================================"

echo "Generating sample properties and users..."
python3 generate_test_data.py

echo "✓ Test data generated"

echo ""
echo "============================================================"
echo "Step 5: Frontend Setup"
echo "============================================================"

read -p "Do you want to set up the React frontend? (Y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    echo "Installing frontend dependencies..."
    cd frontend
    npm install --silent
    cd ..
    echo "✓ Frontend ready"
else
    echo "Skipping frontend setup"
fi

echo ""
echo "============================================================"
echo "✅ Setup Complete!"
echo "============================================================"
echo ""
echo "Test the system:"
echo "  1. Run query examples: python3 query_examples.py"
echo ""
echo "Or start the web interface:"
echo "  1. Terminal 1: python3 api.py"
echo "  2. Terminal 2: cd frontend && npm start"
echo ""
echo "Verification commands:"
echo "  - Check database: docker exec loan_rag_postgres psql -U postgres -d loandb -c '\dt'"
echo "  - Count properties: docker exec loan_rag_postgres psql -U postgres -d loandb -c 'SELECT COUNT(*) FROM properties;'"
echo "  - Test imports: python3 -c 'import langchain; import openai; print(\"✓ OK\")'"
echo ""
echo "🏠 Happy Property Hunting! 🤖"
echo ""
