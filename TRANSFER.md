# 📦 Transferring This Project to Another Machine

This guide helps you set up the Property Loan RAG System on a new machine.

## 🎯 What You Need to Copy

All the essential files are in this repository. The following have been excluded (via `.gitignore`) to reduce size:

**Excluded (743 MB total - will regenerate):**
- ✗ `venv/` - Python virtual environment (393 MB)
- ✗ `frontend/node_modules/` - npm packages (339 MB)
- ✗ `chroma_db/` - Vector database cache (11 MB)
- ✗ `.env` - Your API keys (create new on target machine)

**Included (essential files):**
- ✓ All Python source code (`.py` files)
- ✓ Configuration files (`docker-compose.yml`, `schema.sql`, etc.)
- ✓ Frontend source code (`frontend/src/`, `frontend/public/`)
- ✓ Package definitions (`requirements.txt`, `package.json`)
- ✓ Documentation (all `.md` files)

## 📋 Transfer Methods

### Method 1: Using Git (Recommended)

If you're using Git:

```bash
# On current machine - initialize git if not already done
git init
git add .
git commit -m "Initial commit"

# Push to GitHub/GitLab (create repository first)
git remote add origin <your-repo-url>
git push -u origin main

# On new machine
git clone <your-repo-url>
cd loan-rag
```

### Method 2: Direct Copy (No Git)

**On current machine:**

```bash
# Create a clean archive (excluding large files)
cd /Users/chungta/development/workspace/experiment
tar -czf loan-rag-clean.tar.gz \
  --exclude='venv' \
  --exclude='node_modules' \
  --exclude='chroma_db' \
  --exclude='.env' \
  --exclude='__pycache__' \
  --exclude='.DS_Store' \
  loan-rag/

# This creates a ~5-10 MB archive instead of 750+ MB
```

**Transfer the archive** via:
- USB drive
- Cloud storage (Dropbox, Google Drive, etc.)
- SCP: `scp loan-rag-clean.tar.gz user@newmachine:/path/to/destination/`

**On new machine:**

```bash
# Extract the archive
tar -xzf loan-rag-clean.tar.gz
cd loan-rag
```

### Method 3: Cloud Sync (Dropbox, OneDrive, etc.)

1. Copy the `loan-rag` folder to your cloud sync folder
2. Wait for sync to complete
3. On new machine, download from cloud sync

## 🚀 Setting Up on New Machine

Once you have the files on the new machine, follow these steps:

### 1. Install Prerequisites

Make sure you have installed:
- Python 3.9+
- Docker Desktop
- Node.js 16+

See [README.md](README.md#prerequisites) for installation links.

### 2. Set Up Environment Variables

Create a new `.env` file:

```bash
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
```

**Important:** Add your actual OpenAI API key!

### 3. Start Database

```bash
# Start PostgreSQL in Docker
docker-compose up -d

# Wait 10 seconds for database to initialize
sleep 10

# Create database schema
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql
```

### 4. Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Mac/Linux
# OR: venv\Scripts\activate  # Windows

# Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements_data.txt
```

### 5. Generate Test Data

```bash
# Generate sample properties and users
python3 generate_test_data.py
```

### 6. Set Up Frontend (Optional)

```bash
cd frontend
npm install
cd ..
```

### 7. Test the System

```bash
# Test with example queries
python3 query_examples.py

# Or start the web interface
# Terminal 1:
python3 api.py

# Terminal 2:
cd frontend && npm start
```

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Docker container is running: `docker ps`
- [ ] Database has tables: `docker exec loan_rag_postgres psql -U postgres -d loandb -c "\dt"`
- [ ] Properties exist: `docker exec loan_rag_postgres psql -U postgres -d loandb -c "SELECT COUNT(*) FROM properties;"`
- [ ] Python imports work: `python3 -c "import langchain; import openai; print('✓ OK')"`
- [ ] Query examples run: `python3 query_examples.py`
- [ ] API starts: `python3 api.py` (should see "Uvicorn running...")
- [ ] Frontend builds: `cd frontend && npm start` (should open browser)

## 📊 Size Comparison

**Before cleanup:**
- Total size: ~750 MB
- Transfer time: 5-30 minutes (depending on connection)

**After cleanup:**
- Total size: ~5-10 MB
- Transfer time: < 1 minute

**Regeneration time on new machine:**
- Virtual environment: 2-3 minutes
- Node modules: 1-2 minutes
- Vector database: Auto-generated on first query
- **Total setup time: ~5 minutes**

## 🔧 Troubleshooting Transfer Issues

### "Docker container won't start on new machine"

```bash
# Remove any conflicting containers
docker-compose down
docker system prune -a

# Start fresh
docker-compose up -d
```

### "Module not found" errors

```bash
# Make sure virtual environment is activated
which python3  # Should show path in venv/

# Reinstall dependencies
pip install -r requirements.txt
pip install -r requirements_data.txt
```

### "Port already in use"

```bash
# Check what's using the port
lsof -i :5470  # Database
lsof -i :8000  # API
lsof -i :3000  # Frontend

# Change ports in docker-compose.yml and .env if needed
```

### "Database schema missing"

```bash
# Recreate schema
docker exec -i loan_rag_postgres psql -U postgres -d loandb < schema.sql

# Regenerate data
python3 generate_test_data.py
```

## 🎓 What Gets Regenerated

On the new machine, these will be automatically recreated:

1. **Virtual Environment** (`venv/`) - Clean install of Python packages
2. **Node Modules** (`node_modules/`) - Clean install of npm packages
3. **Vector Database** (`chroma_db/`) - Auto-created on first query
4. **Test Data** - Generated via `generate_test_data.py`

## 📝 Important Notes

- **Never commit `.env` file** - It contains sensitive API keys
- **API keys are not transferable** - Create new keys or copy securely
- **Database data is not included** - Regenerate test data on new machine
- **Vector embeddings are not included** - Will be generated on first use

## 🆘 Need Help?

If you encounter issues during transfer:

1. Check [README.md](README.md#troubleshooting) troubleshooting section
2. Verify all prerequisites are installed
3. Ensure Docker is running
4. Check that your OpenAI API key is valid

---

**Ready to transfer?** Choose your method above and follow the setup steps!

🏠 **Happy Property Hunting on Your New Machine!** 🤖
