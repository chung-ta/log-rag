"""
============================================================
Property Loan RAG System - Main Implementation
============================================================

This is an AI-powered property recommendation system that uses:
- RAG (Retrieval Augmented Generation) to combine database data with AI
- OpenAI's GPT for natural language understanding
- Vector embeddings for semantic search
- PostgreSQL for structured data storage
- User preferences and behavioral learning for personalization

For beginners: This file contains the core logic of the system.
Read the comments carefully to understand how each part works!

Author: Property Loan RAG Team
Version: 1.0.0
"""

# ============================================================
# IMPORTS
# ============================================================
# These are external libraries we use. Make sure you ran:
# pip install -r requirements.txt

# Standard library imports (built into Python)
import os  # For reading environment variables
import sys  # For system-level operations
from typing import Dict, List, Optional, Any  # For type hints (makes code clearer)
from datetime import datetime  # For working with dates and times

# Third-party imports (from requirements.txt)
import psycopg2  # PostgreSQL database adapter
from psycopg2.extras import RealDictCursor  # Returns query results as dictionaries
from dotenv import load_dotenv  # Loads .env file into environment variables

# LangChain imports - Framework for building LLM applications
from langchain_openai import ChatOpenAI, OpenAIEmbeddings  # OpenAI integrations
from langchain_community.vectorstores import Chroma  # Vector database
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text chunking
from langchain.schema import Document  # Document format for LangChain
from langchain.chains import RetrievalQA  # Question-answering chain

# Rich library for beautiful terminal output (optional but nice)
try:
    from rich.console import Console
    from rich.progress import Progress, SpinnerColumn, TextColumn
    console = Console()
except ImportError:
    # If rich is not installed, create a simple fallback
    class Console:
        def print(self, *args, **kwargs):
            print(*args)
    console = Console()


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================
# This loads settings from the .env file (like database password, API keys)
# The .env file should NEVER be committed to Git!
load_dotenv()


# ============================================================
# CLASS: PersonalizedPropertyRAG
# ============================================================
# This is the main class that powers the entire system
# Think of a class as a blueprint for creating objects
# It groups together related data and functions

class PersonalizedPropertyRAG:
    """
    Main class for the AI-powered property recommendation system.

    This class handles:
    1. Connecting to PostgreSQL database
    2. Loading property and user data
    3. Creating vector embeddings for semantic search
    4. Answering natural language questions about properties
    5. Providing personalized recommendations based on user preferences

    For beginners:
    - __init__ is the constructor (runs when you create a new instance)
    - self refers to the instance itself
    - Methods (functions inside a class) operate on the instance's data
    """

    def __init__(self):
        """
        Initialize the RAG system.

        This is the constructor - it runs automatically when you create a new
        PersonalizedPropertyRAG object. It sets up all the necessary components:
        - Database connection
        - OpenAI client
        - Vector store
        """
        console.print("[bold cyan]Initializing Property Loan RAG System...[/bold cyan]")

        # --------------------------------------------------------
        # 1. Load configuration from environment variables
        # --------------------------------------------------------
        # os.getenv() reads variables from .env file
        # The second argument is the default value if not found
        self.db_config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': int(os.getenv('DB_PORT', 5432)),
            'database': os.getenv('DB_NAME', 'loandb'),
            'user': os.getenv('DB_USER', 'postgres'),
            'password': os.getenv('DB_PASSWORD', 'postgres')
        }

        # OpenAI configuration
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        if not self.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY not found! Please set it in your .env file.\n"
                "Get your API key from: https://platform.openai.com/api-keys"
            )

        self.model_name = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        self.embedding_model = os.getenv('OPENAI_EMBEDDING_MODEL', 'text-embedding-3-small')
        self.temperature = float(os.getenv('OPENAI_TEMPERATURE', 0.7))

        # ChromaDB configuration (vector database)
        self.chroma_persist_dir = os.getenv('CHROMA_PERSIST_DIRECTORY', './chroma_db')
        self.chroma_collection = os.getenv('CHROMA_COLLECTION_NAME', 'property_loans')

        # --------------------------------------------------------
        # 2. Initialize database connection
        # --------------------------------------------------------
        console.print("[yellow]Connecting to PostgreSQL database...[/yellow]")
        self.db_conn = self._connect_to_database()
        console.print("[green]✓ Database connected successfully![/green]")

        # --------------------------------------------------------
        # 3. Initialize OpenAI clients
        # --------------------------------------------------------
        console.print("[yellow]Initializing OpenAI clients...[/yellow]")

        # ChatOpenAI: Used for generating natural language responses
        # Think of this as the "brain" that understands and responds to questions
        self.llm = ChatOpenAI(
            model=self.model_name,
            temperature=self.temperature
        )

        # OpenAIEmbeddings: Converts text to vector embeddings
        # This allows us to find similar properties based on meaning, not just keywords
        self.embeddings = OpenAIEmbeddings(
            model=self.embedding_model
        )
        console.print("[green]✓ OpenAI clients initialized![/green]")

        # --------------------------------------------------------
        # 4. Initialize placeholders for vector store and QA chain
        # --------------------------------------------------------
        # IMPORTANT FOR BEGINNERS:
        # These start as None because they require expensive operations
        # (loading data, creating embeddings) that take time.
        #
        # They will be created when you call initialize_system()
        #
        # Think of __init__ as "quick setup" (connections, config)
        # and initialize_system() as "heavy loading" (data, embeddings)
        self.vector_store = None  # Will be created by initialize_system()
        self.qa_chain = None      # Will be created by build_vector_store()

        # Track initialization state
        self._is_initialized = False

        console.print("[bold green]✓ System initialized successfully![/bold green]\n")
        console.print("[yellow]⚠️  Next step: Call initialize_system() to load data and build vector store[/yellow]\n")

    @property
    def is_ready(self) -> bool:
        """
        Check if the system is fully initialized and ready to answer queries.

        Returns:
            bool: True if system is ready, False otherwise

        For beginners:
        - Use this to check if you can call simple_query() or query_with_personalization()
        - If False, you need to call initialize_system() first

        Example:
            rag = PersonalizedPropertyRAG()
            if not rag.is_ready:
                rag.initialize_system()
            result = rag.simple_query("Show me homes")
        """
        return self._is_initialized and self.qa_chain is not None

    def _connect_to_database(self) -> psycopg2.extensions.connection:
        """
        Establish connection to PostgreSQL database.

        Returns:
            psycopg2.connection: Active database connection

        Raises:
            Exception: If connection fails

        For beginners:
        - This is a "private" method (starts with _)
        - Private methods are meant for internal use only
        - psycopg2 is the PostgreSQL adapter for Python
        """
        try:
            # Create database connection using the configuration from .env
            conn = psycopg2.connect(**self.db_config)
            return conn
        except Exception as e:
            # If connection fails, print an error and exit
            console.print(f"[bold red]✗ Database connection failed: {e}[/bold red]")
            console.print("\n[yellow]Troubleshooting tips:[/yellow]")
            console.print("1. Is PostgreSQL running? Try: docker-compose up -d")
            console.print("2. Are your credentials correct in .env?")
            console.print("3. Does the database 'loandb' exist?")
            sys.exit(1)

    def load_property_data(self) -> List[Dict]:
        """
        Load all property data from the database.

        This method retrieves comprehensive property information by joining
        multiple tables: properties, property_features, and neighborhoods.

        Returns:
            List[Dict]: List of dictionaries, each containing one property's data

        For beginners:
        - SQL JOINs combine data from multiple tables
        - LEFT JOIN keeps all properties even if some data is missing
        - cursor.fetchall() retrieves all rows from the query result
        """
        console.print("[yellow]Loading property data from database...[/yellow]")

        # Create a cursor to execute SQL queries
        # RealDictCursor returns results as dictionaries instead of tuples
        cursor = self.db_conn.cursor(cursor_factory=RealDictCursor)

        # SQL query to get comprehensive property information
        # This joins three tables to get complete property details
        query = """
            SELECT
                -- Property basic information
                p.property_id,
                p.address,
                p.city,
                p.state,
                p.zip_code,
                p.property_type,
                p.bedrooms,
                p.bathrooms,
                p.square_footage,
                p.lot_size,
                p.year_built,
                p.property_value,
                p.monthly_hoa_fee,
                p.annual_property_tax,
                p.condition,
                p.listing_status,
                p.description,

                -- Property features (from property_features table)
                pf.garage_spaces,
                pf.has_pool,
                pf.has_backyard,
                pf.backyard_sqft,
                pf.has_home_office,
                pf.has_solar_panels,
                pf.kitchen_updated,
                pf.energy_rating,
                pf.has_fireplace,
                pf.single_story,

                -- Neighborhood information (from neighborhoods table)
                n.neighborhood_name,
                n.elementary_school_rating,
                n.middle_school_rating,
                n.high_school_rating,
                n.walk_score,
                n.crime_rating,
                n.median_home_price as neighborhood_median_price

            FROM properties p
            LEFT JOIN property_features pf ON p.property_id = pf.property_id
            LEFT JOIN neighborhoods n ON p.neighborhood_id = n.neighborhood_id
            WHERE p.listing_status = 'available'
            ORDER BY p.property_id;
        """

        try:
            # Execute the query
            cursor.execute(query)

            # Fetch all results
            properties = cursor.fetchall()

            console.print(f"[green]✓ Loaded {len(properties)} properties from database[/green]")

            # Close the cursor (good practice to free resources)
            cursor.close()

            return properties

        except Exception as e:
            console.print(f"[bold red]✗ Error loading properties: {e}[/bold red]")
            cursor.close()
            return []

    def create_property_documents(self, properties: List[Dict]) -> List[Document]:
        """
        Convert property data into LangChain Document objects.

        Documents are the format LangChain uses for RAG. Each document contains:
        - page_content: The text that will be embedded and searched
        - metadata: Structured data associated with the document

        Args:
            properties: List of property dictionaries from database

        Returns:
            List[Document]: List of LangChain Document objects

        For beginners:
        - We convert structured data (from database) into text for the AI
        - The AI can then understand and search this text semantically
        - Metadata preserves the structured data for filtering
        """
        console.print("[yellow]Creating property documents for vector store...[/yellow]")

        documents = []

        # Loop through each property and create a Document
        for prop in properties:
            # --------------------------------------------------------
            # Create a rich text description for the AI
            # --------------------------------------------------------
            # This text is what the AI will search and analyze
            # We include all relevant information in natural language

            # Format price nicely (e.g., $1,250,000)
            price_formatted = f"${prop['property_value']:,.0f}" if prop['property_value'] else "Price not listed"

            # Build the document text
            content = f"""
Property ID: {prop['property_id']}
Address: {prop['address']}, {prop['city']}, {prop['state']} {prop['zip_code']}
Type: {prop['property_type']}
Price: {price_formatted}

Specifications:
- {prop['bedrooms']} bedrooms, {prop['bathrooms']} bathrooms
- {int(prop['square_footage'] or 0):,} square feet
- Built in {prop['year_built']}
- Condition: {prop['condition']}

Features:
- Garage: {prop.get('garage_spaces', 0)} spaces
- Pool: {'Yes' if prop.get('has_pool') else 'No'}
- Yard: {'Yes' if prop.get('has_backyard') else 'No'} {f"({int(prop['backyard_sqft']):,} sq ft)" if prop.get('backyard_sqft') else ''}
- Home Office: {'Yes' if prop.get('has_home_office') else 'No'}
- Solar Panels: {'Yes' if prop.get('has_solar_panels') else 'No'}
- Updated Kitchen: {'Yes' if prop.get('kitchen_updated') else 'No'}
- Fireplace: {'Yes' if prop.get('has_fireplace') else 'No'}
- Single Story: {'Yes' if prop.get('single_story') else 'No'}
- Energy Rating: {prop.get('energy_rating', 'Not rated')}

Financial:
- Monthly HOA: ${float(prop.get('monthly_hoa_fee') or 0):,.0f}
- Annual Property Tax: ${float(prop.get('annual_property_tax') or 0):,.0f}

Neighborhood: {prop.get('neighborhood_name', 'N/A')}
School Ratings (1-10):
- Elementary: {prop.get('elementary_school_rating', 'N/A')}
- Middle: {prop.get('middle_school_rating', 'N/A')}
- High: {prop.get('high_school_rating', 'N/A')}
Walkability Score: {prop.get('walk_score', 'N/A')}/100
Crime Rating: {prop.get('crime_rating', 'N/A')}

Description: {prop.get('description', 'No description available')}
"""

            # --------------------------------------------------------
            # Create metadata dictionary
            # --------------------------------------------------------
            # Metadata allows filtering and structured access
            # While the content is searched semantically, metadata is exact
            metadata = {
                'property_id': int(prop['property_id']),
                'city': str(prop['city']),
                'bedrooms': int(prop['bedrooms']),
                'bathrooms': float(prop['bathrooms']) if prop['bathrooms'] else 0.0,
                'price': float(prop['property_value']) if prop['property_value'] else 0.0,
                'property_type': str(prop['property_type']),
                'has_pool': bool(prop.get('has_pool')),
                'has_backyard': bool(prop.get('has_backyard')),
                'school_rating': float(prop.get('elementary_school_rating')) if prop.get('elementary_school_rating') else 0.0,
            }

            # Create LangChain Document object
            doc = Document(page_content=content, metadata=metadata)
            documents.append(doc)

        console.print(f"[green]✓ Created {len(documents)} property documents[/green]")
        return documents

    def build_vector_store(self, documents: List[Document]) -> None:
        """
        Build or update the ChromaDB vector store with property documents.

        ═══════════════════════════════════════════════════════════════
        CRITICAL: This is where self.qa_chain gets created!
        ═══════════════════════════════════════════════════════════════

        The vector store converts text into mathematical vectors (embeddings)
        that capture semantic meaning. This allows us to find similar properties
        based on meaning, not just keyword matching.

        Args:
            documents: List of LangChain Document objects

        For beginners:
        - Vector embeddings are numerical representations of text
        - Similar meanings = similar vectors
        - ChromaDB stores these vectors for fast similarity search
        - The vectors are stored on disk (persist_directory) so we don't have to recreate them
        - At the END of this method, self.qa_chain changes from None to RetrievalQA object
        """
        console.print("[yellow]Building vector store (this may take a minute)...[/yellow]")

        try:
            # ┌─────────────────────────────────────────────────────────┐
            # │ STEP 1: Create ChromaDB vector store                    │
            # └─────────────────────────────────────────────────────────┘
            # from_documents() automatically:
            # 1. Calls OpenAI Embeddings API for each document
            # 2. Stores the 1536-dimensional vectors in ChromaDB
            # 3. Saves to disk (./chroma_db/) for future use
            console.print("[yellow]  → Creating embeddings (calls OpenAI API for each property)...[/yellow]")
            self.vector_store = Chroma.from_documents(
                documents=documents,
                embedding=self.embeddings,  # OpenAIEmbeddings instance
                collection_name=self.chroma_collection,
                persist_directory=self.chroma_persist_dir
            )

            console.print("[green]✓ Vector store built successfully![/green]")

            # ┌─────────────────────────────────────────────────────────┐
            # │ STEP 2: Create QA chain (THIS CREATES qa_chain!)        │
            # └─────────────────────────────────────────────────────────┘
            # BEFORE this line: self.qa_chain = None
            # AFTER this line:  self.qa_chain = RetrievalQA object
            #
            # This chain combines:
            # 1. Retriever: Finds relevant documents from vector store
            # 2. LLM: Generates answers based on retrieved documents
            console.print("[yellow]  → Creating QA chain (combines retrieval + LLM)...[/yellow]")

            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,                    # ChatOpenAI (GPT-3.5-turbo)
                chain_type="stuff",              # "stuff" = put all context into one prompt
                retriever=self.vector_store.as_retriever(
                    search_kwargs={"k": 5}       # Retrieve top 5 most similar properties
                ),
                return_source_documents=True     # Return which properties were used
            )
            # ← IMPORTANT: qa_chain is NOW a RetrievalQA object (was None before)

            console.print("[green]✓ QA chain created successfully![/green]")
            console.print(f"[dim]  Type: {type(self.qa_chain).__name__}[/dim]")
            console.print(f"[dim]  This object has __call__ method, making it callable[/dim]")

        except Exception as e:
            console.print(f"[bold red]✗ Error building vector store: {e}[/bold red]")
            raise

    def get_user_profile(self, user_id: int) -> Optional[Dict]:
        """
        Retrieve a user's profile and preferences from the database.

        This gets everything we know about a user:
        - Family size and composition
        - Budget constraints
        - Property preferences
        - Must-have features
        - Priority rankings

        Args:
            user_id: The unique identifier for the user

        Returns:
            Dict with user profile data, or None if user not found

        For beginners:
        - Optional[Dict] means the function returns either a Dict or None
        - This is called a "type hint" - it helps other developers understand your code
        """
        cursor = self.db_conn.cursor(cursor_factory=RealDictCursor)

        query = """
            SELECT * FROM users WHERE user_id = %s;
        """

        try:
            # %s is a placeholder - psycopg2 safely inserts the user_id
            # This prevents SQL injection attacks!
            cursor.execute(query, (user_id,))
            user = cursor.fetchone()
            cursor.close()
            return dict(user) if user else None

        except Exception as e:
            console.print(f"[bold red]✗ Error fetching user profile: {e}[/bold red]")
            cursor.close()
            return None

    def get_user_interactions(self, user_id: int, limit: int = 20) -> List[Dict]:
        """
        Get a user's recent interactions with properties.

        Interactions include:
        - Properties they viewed
        - Properties they saved
        - Properties they dismissed (and why)
        - Time spent on each property

        This behavioral data is crucial for learning what users ACTUALLY want
        (which often differs from what they SAY they want!)

        Args:
            user_id: The user's unique identifier
            limit: Maximum number of interactions to retrieve

        Returns:
            List of interaction dictionaries
        """
        cursor = self.db_conn.cursor(cursor_factory=RealDictCursor)

        query = """
            SELECT
                ui.interaction_type,
                ui.interaction_timestamp,
                ui.time_spent_seconds,
                ui.user_rating,
                ui.dismissal_reason,
                ui.saved_reason,
                p.property_id,
                p.address,
                p.city,
                p.bedrooms,
                p.property_value
            FROM user_interactions ui
            JOIN properties p ON ui.property_id = p.property_id
            WHERE ui.user_id = %s
            ORDER BY ui.interaction_timestamp DESC
            LIMIT %s;
        """

        try:
            cursor.execute(query, (user_id, limit))
            interactions = cursor.fetchall()
            cursor.close()
            return interactions

        except Exception as e:
            console.print(f"[bold red]✗ Error fetching interactions: {e}[/bold red]")
            cursor.close()
            return []

    def build_personalized_context(self, user_id: int, query: str) -> str:
        """
        Build a rich context string for personalized recommendations.

        This is where the magic happens! We combine:
        1. User profile (what they say they want)
        2. Interaction history (what they actually engage with)
        3. Matching properties (from vector search)

        The AI uses this context to generate personalized, intelligent responses.

        Args:
            user_id: The user's unique identifier
            query: The natural language question/request

        Returns:
            A comprehensive context string for the AI
        """
        # --------------------------------------------------------
        # 1. Get user profile
        # --------------------------------------------------------
        user = self.get_user_profile(user_id)
        if not user:
            return f"Error: User {user_id} not found."

        # --------------------------------------------------------
        # 2. Get user interaction history
        # --------------------------------------------------------
        interactions = self.get_user_interactions(user_id)

        # --------------------------------------------------------
        # 3. Search for relevant properties using vector search
        # --------------------------------------------------------
        # This finds properties semantically similar to the query
        if self.vector_store:
            relevant_docs = self.vector_store.similarity_search(query, k=5)
        else:
            relevant_docs = []

        # --------------------------------------------------------
        # 4. Build the context string
        # --------------------------------------------------------
        # This context gives the AI everything it needs to provide
        # a personalized, informed response

        context = f"""
=== USER PROFILE ===
Name: {user.get('full_name', 'Not provided')}
Email: {user['email']}

Family Composition:
- Family size: {user.get('family_size', 'Not specified')} people
- Children: {user.get('num_children', 0)}
- Has pets: {'Yes' if user.get('has_pets') else 'No'}

Budget:
- Range: ${user.get('min_budget', 0):,.0f} - ${user.get('max_budget', 0):,.0f}
- Down payment available: ${user.get('down_payment_available', 0):,.0f}

Property Preferences:
- Bedrooms: {user.get('preferred_bedrooms_min', 'any')} - {user.get('preferred_bedrooms_max', 'any')}
- Bathrooms: {user.get('preferred_bathrooms_min', 'any')}+
- Preferred cities: {', '.join(user.get('preferred_cities', []) or ['Any'])}

Must-Have Features:
- Yard: {'Required' if user.get('must_have_yard') else 'Not required'}
- Pool: {'Required' if user.get('must_have_pool') else 'Not required'}
- Garage: {'Required' if user.get('must_have_garage') else 'Not required'}
- Home office: {'Required' if user.get('must_have_home_office') else 'Not required'}

Priorities (1-10 scale):
- School quality: {user.get('priority_school_quality', 5)}/10
- Walkability: {user.get('priority_walkability', 5)}/10
- Outdoor space: {user.get('priority_outdoor_space', 5)}/10
- Home office: {user.get('priority_home_office', 5)}/10

=== INTERACTION HISTORY ===
"""

        # Add recent interactions
        if interactions:
            context += "Recent activity:\n"
            for interaction in interactions[:10]:  # Show last 10 interactions
                context += f"- {interaction['interaction_type'].upper()}: {interaction['address']} "
                context += f"({interaction['bedrooms']} bed, ${interaction['property_value']:,.0f})"
                if interaction.get('saved_reason'):
                    context += f" - Reason: {interaction['saved_reason']}"
                if interaction.get('dismissal_reason'):
                    context += f" - Dismissed: {interaction['dismissal_reason']}"
                context += "\n"
        else:
            context += "No previous interactions.\n"

        # Add relevant properties from vector search
        if relevant_docs:
            context += "\n=== RELEVANT PROPERTIES ===\n"
            for i, doc in enumerate(relevant_docs, 1):
                context += f"\nProperty {i}:\n{doc.page_content}\n"

        return context

    def query_with_personalization(self, user_id: int, natural_query: str) -> Dict:
        """
        Answer a natural language query with full personalization.

        This is the main method you'll use to interact with the system!

        Example queries:
        - "Show me properties that fit my family"
        - "I need a home office and good schools. What do you recommend?"
        - "Compare these properties for my needs"

        Args:
            user_id: The user's unique identifier
            natural_query: The question in natural language

        Returns:
            Dictionary containing:
            - 'answer': The AI's personalized response
            - 'properties': List of relevant properties
            - 'context_used': The context that was provided to the AI

        For beginners:
        - This method orchestrates everything
        - It combines user data, property data, and AI intelligence
        - The result is a personalized, context-aware recommendation
        """
        console.print(f"\n[bold cyan]Processing query for user {user_id}...[/bold cyan]")
        console.print(f"[italic]Query: {natural_query}[/italic]\n")

        # --------------------------------------------------------
        # 1. Build personalized context
        # --------------------------------------------------------
        context = self.build_personalized_context(user_id, natural_query)

        # --------------------------------------------------------
        # 2. Create personalized prompt for the AI
        # --------------------------------------------------------
        # This prompt gives the AI clear instructions on how to respond
        prompt = f"""
You are an expert real estate advisor helping a client find their perfect property.

{context}

USER QUESTION: "{natural_query}"

INSTRUCTIONS:
1. Analyze the user's profile, preferences, and interaction history
2. Reference specific properties that match their needs
3. Explain WHY each recommendation fits their requirements
4. Consider their budget, family size, and must-have features
5. Use insights from their past interactions
6. Be specific and actionable
7. If they have children, emphasize school quality
8. If they work from home, emphasize home office space
9. Always be honest about trade-offs

Provide a thoughtful, personalized recommendation that addresses their specific situation.
"""

        # --------------------------------------------------------
        # 3. Get AI response
        # --------------------------------------------------------
        try:
            if self.qa_chain:
                # Use the QA chain for responses with source documents
                result = self.qa_chain({"query": prompt})
                answer = result['result']
                source_docs = result.get('source_documents', [])
            else:
                # Fallback: Use LLM directly
                response = self.llm.invoke(prompt)
                answer = response.content
                source_docs = []

            console.print("[green]✓ Response generated![/green]\n")

            # --------------------------------------------------------
            # 4. Return structured result
            # --------------------------------------------------------
            return {
                'answer': answer,
                'properties': [doc.metadata for doc in source_docs],
                'context_used': context,
                'user_id': user_id,
                'query': natural_query,
                'timestamp': datetime.now().isoformat()
            }

        except Exception as e:
            console.print(f"[bold red]✗ Error generating response: {e}[/bold red]")
            return {
                'answer': f"I apologize, but I encountered an error: {str(e)}",
                'properties': [],
                'context_used': context,
                'error': str(e)
            }

    def simple_query(self, query: str) -> Dict:
        """
        Answer a general question without personalization.

        ═══════════════════════════════════════════════════════════════
        IMPORTANT: Call initialize_system() first, or this won't work!
        ═══════════════════════════════════════════════════════════════

        This method uses the QA chain to answer questions by:
        1. Converting your query to an embedding (OpenAI Embeddings API)
        2. Finding 5 most similar properties (ChromaDB similarity search)
        3. Generating an answer using GPT (OpenAI Chat Completions API)

        Use this for queries that don't require user context, like:
        - "What properties are available in San Jose?"
        - "Show me all homes with pools"
        - "What's the average price in Palo Alto?"

        Args:
            query: The natural language question

        Returns:
            Dictionary with:
            - 'answer': The AI-generated response
            - 'properties': List of properties used to generate the answer
            - 'timestamp': When the query was processed

        For beginners:
        - This is where self.qa_chain({"query": query}) gets called
        - qa_chain must be a RetrievalQA object (not None)
        - If you get an error, check: rag.is_ready should be True

        Example:
            rag = PersonalizedPropertyRAG()
            rag.initialize_system()  # Creates qa_chain
            result = rag.simple_query("Show me homes with pools")
            print(result['answer'])
        """
        console.print(f"\n[bold cyan]Processing general query...[/bold cyan]")
        console.print(f"[italic]Query: {query}[/italic]\n")

        # ┌─────────────────────────────────────────────────────────┐
        # │ Safety Check: Is the system ready?                      │
        # └─────────────────────────────────────────────────────────┘
        if not self.is_ready:
            error_msg = (
                "❌ System not initialized!\n\n"
                "You need to call initialize_system() before querying.\n\n"
                "Example:\n"
                "  rag = PersonalizedPropertyRAG()\n"
                "  rag.initialize_system()  # ← This creates qa_chain\n"
                "  result = rag.simple_query('...')\n\n"
                f"Current state:\n"
                f"  - qa_chain: {type(self.qa_chain).__name__ if self.qa_chain else 'None'}\n"
                f"  - is_ready: {self.is_ready}\n"
            )
            console.print(f"[bold red]{error_msg}[/bold red]")
            return {
                'answer': error_msg,
                'properties': [],
                'timestamp': datetime.now().isoformat()
            }

        try:
            # ┌─────────────────────────────────────────────────────────┐
            # │ This is THE KEY LINE where OpenAI gets called!          │
            # │                                                          │
            # │ self.qa_chain is a RetrievalQA object                   │
            # │ Calling it with () invokes __call__ method              │
            # │ This triggers:                                           │
            # │   1. Embeddings API (convert query to vector)           │
            # │   2. ChromaDB search (find similar properties)          │
            # │   3. Chat Completions API (generate answer)             │
            # └─────────────────────────────────────────────────────────┘
            console.print("[yellow]→ Calling QA chain (this makes 2 OpenAI API calls)...[/yellow]")
            result = self.qa_chain({"query": query})

            console.print(f"[green]✓ Got answer from {len(result.get('source_documents', []))} properties[/green]\n")

            return {
                'answer': result['result'],
                'properties': [doc.metadata for doc in result.get('source_documents', [])],
                'timestamp': datetime.now().isoformat()
            }

        except Exception as e:
            console.print(f"[bold red]✗ Error during query: {e}[/bold red]")
            return {
                'answer': f"Error: {str(e)}",
                'properties': [],
                'timestamp': datetime.now().isoformat()
            }

    def initialize_system(self) -> bool:
        """
        Initialize the complete system by loading data and building vector store.

        ═══════════════════════════════════════════════════════════════
        IMPORTANT: This is the SECOND step in setup (after __init__)
        ═══════════════════════════════════════════════════════════════

        What this method does:
        1. Loads all properties from the PostgreSQL database
        2. Converts properties into text documents for the AI
        3. Creates embeddings (vectors) for semantic search
        4. Builds the ChromaDB vector store
        5. Creates the QA chain (combines retrieval + LLM)

        After this completes, self.qa_chain will be a RetrievalQA object
        (it starts as None in __init__)

        Returns:
            bool: True if successful, False otherwise

        For beginners:
        - You MUST call this before making any queries!
        - First call takes 1-2 minutes (creating embeddings)
        - Subsequent calls are faster (embeddings cached in ./chroma_db/)
        - If this returns False, check your database has properties

        Example usage:
            # Step 1: Create RAG object (fast - just connections)
            rag = PersonalizedPropertyRAG()

            # Step 2: Initialize system (slow - loads data & embeddings)
            if not rag.initialize_system():
                print("Failed! Check database has properties.")
                exit(1)

            # Step 3: Now you can query (fast - uses cached embeddings)
            result = rag.simple_query("Show me homes with pools")
        """
        try:
            console.print("\n[bold magenta]=== Phase 2: Loading Data & Building AI Components ===[/bold magenta]\n")

            # ┌─────────────────────────────────────────────────────────┐
            # │ Step 1: Load properties from database                   │
            # └─────────────────────────────────────────────────────────┘
            console.print("[cyan]Step 1/3: Loading properties from database...[/cyan]")
            properties = self.load_property_data()
            if not properties:
                console.print("[bold red]No properties found in database![/bold red]")
                console.print("[yellow]Run: python generate_test_data.py[/yellow]")
                return False

            # ┌─────────────────────────────────────────────────────────┐
            # │ Step 2: Convert to LangChain documents                  │
            # └─────────────────────────────────────────────────────────┘
            console.print("[cyan]Step 2/3: Creating property documents...[/cyan]")
            documents = self.create_property_documents(properties)

            # ┌─────────────────────────────────────────────────────────┐
            # │ Step 3: Build vector store & QA chain                   │
            # │ This is where self.qa_chain gets created!               │
            # └─────────────────────────────────────────────────────────┘
            console.print("[cyan]Step 3/3: Building vector store and QA chain...[/cyan]")
            self.build_vector_store(documents)

            # Mark system as initialized
            self._is_initialized = True

            console.print("\n[bold green]✓✓✓ System fully initialized and ready! ✓✓✓[/bold green]\n")
            console.print(f"[green]→ qa_chain type: {type(self.qa_chain).__name__}[/green]")
            console.print(f"[green]→ Vector store has {len(documents)} property documents[/green]")
            console.print(f"[green]→ Ready for queries via simple_query() or query_with_personalization()[/green]\n")
            return True

        except Exception as e:
            console.print(f"\n[bold red]✗✗✗ Initialization failed: {e} ✗✗✗[/bold red]\n")
            self._is_initialized = False
            return False

    def close(self):
        """
        Clean up resources and close connections.

        Always call this when you're done using the system!
        It ensures:
        - Database connections are properly closed
        - No resource leaks

        For beginners:
        - This is like turning off a machine when you're done
        - Always good practice to clean up after yourself
        """
        if self.db_conn:
            self.db_conn.close()
            console.print("[yellow]Database connection closed.[/yellow]")


# ============================================================
# MAIN EXECUTION
# ============================================================
# This code only runs if you execute this file directly
# (not when importing it as a module)

if __name__ == "__main__":
    """
    This is a simple demonstration of how to use the system.

    For beginners:
    - if __name__ == "__main__": is a Python idiom
    - This block only runs when you execute: python loan_rag_system.py
    - It doesn't run when you import this file in another script
    """

    console.print("\n[bold magenta]╔═══════════════════════════════════════════════════════════╗[/bold magenta]")
    console.print("[bold magenta]║   Property Loan RAG System - Demonstration               ║[/bold magenta]")
    console.print("[bold magenta]╚═══════════════════════════════════════════════════════════╝[/bold magenta]\n")

    try:
        # Create RAG system instance
        rag = PersonalizedPropertyRAG()

        # Initialize the system
        if not rag.initialize_system():
            console.print("[bold red]Failed to initialize system. Exiting.[/bold red]")
            sys.exit(1)

        # Example: Simple general query
        console.print("\n[bold]Example 1: General Query[/bold]")
        console.print("─" * 60)
        result = rag.simple_query("What properties are available under $1 million?")
        console.print(f"\n[cyan]Answer:[/cyan]\n{result['answer']}\n")

        # Example: Personalized query for a specific user
        console.print("\n[bold]Example 2: Personalized Query (User ID: 1)[/bold]")
        console.print("─" * 60)
        result = rag.query_with_personalization(
            user_id=1,
            natural_query="I have a family of 8. Which properties would work for us?"
        )
        console.print(f"\n[cyan]Answer:[/cyan]\n{result['answer']}\n")

        # Clean up
        rag.close()

        console.print("\n[bold green]✓ Demonstration complete![/bold green]\n")

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user. Exiting...[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[bold red]Error: {e}[/bold red]")
        import traceback
        console.print(traceback.format_exc())
        sys.exit(1)
