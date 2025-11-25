"""
============================================================
Property Loan RAG System - FastAPI Backend
============================================================

This is a REST API backend that exposes the Property Loan RAG system
as web endpoints that can be called from a React frontend or any HTTP client.

For beginners:
- FastAPI is a modern Python web framework for building APIs
- REST API = endpoints that respond to HTTP requests (GET, POST, etc.)
- This allows your AI system to be accessed from a web browser

To run this server:
    uvicorn api:app --reload --host 0.0.0.0 --port 8000

Then visit:
    http://localhost:8000/docs  (for interactive API documentation)

Author: Property Loan RAG Team
Version: 1.0.0
"""

# ============================================================
# IMPORTS
# ============================================================

# Standard library imports
import os
from typing import Dict, List, Optional
from datetime import datetime

# FastAPI imports
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# Our RAG system
from loan_rag_system import PersonalizedPropertyRAG, console

# ============================================================
# PYDANTIC MODELS (Request/Response Schemas)
# ============================================================
# These define the structure of data sent to/from the API
# Think of them as "contracts" for API communication

class QueryRequest(BaseModel):
    """
    Request body for simple queries.

    For beginners:
    - BaseModel is from Pydantic - it validates data automatically
    - Field() adds descriptions for API documentation
    - Example shows what valid data looks like
    """
    query: str = Field(
        ...,  # ... means required
        description="Natural language query about properties",
        example="Show me properties under $1 million with good schools"
    )


class PersonalizedQueryRequest(BaseModel):
    """
    Request body for personalized queries with user context.
    """
    user_id: int = Field(
        ...,
        description="Unique identifier for the user",
        example=1,
        ge=1  # ge = greater than or equal to 1
    )
    query: str = Field(
        ...,
        description="Natural language query",
        example="I have a family of 8. Which properties would work for us?"
    )


class QueryResponse(BaseModel):
    """
    Response structure for query results.
    """
    answer: str = Field(description="AI-generated response to the query")
    properties: List[Dict] = Field(description="List of relevant properties")
    timestamp: str = Field(description="When the query was processed")
    user_id: Optional[int] = Field(None, description="User ID if personalized query")


class UserProfileResponse(BaseModel):
    """
    Response structure for user profile data.
    """
    user_id: int
    email: str
    full_name: Optional[str]
    family_size: Optional[int]
    min_budget: Optional[float]
    max_budget: Optional[float]
    preferred_bedrooms_min: Optional[int]
    preferred_bedrooms_max: Optional[int]
    preferred_cities: Optional[List[str]]
    priority_school_quality: Optional[int]
    must_have_yard: Optional[bool]
    must_have_pool: Optional[bool]


class PropertySummary(BaseModel):
    """
    Summary information for a property listing.
    """
    property_id: int
    address: str
    city: str
    bedrooms: int
    bathrooms: float
    property_value: float
    property_type: str


class HealthCheckResponse(BaseModel):
    """
    Health check response to verify API is running.
    """
    status: str
    timestamp: str
    database_connected: bool
    vector_store_initialized: bool


# ============================================================
# FASTAPI APPLICATION SETUP
# ============================================================

# Create FastAPI app instance
app = FastAPI(
    title="Property Loan RAG API",
    description="AI-powered property recommendation system with personalization",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI documentation
    redoc_url="/redoc"  # ReDoc documentation
)

# ============================================================
# CORS MIDDLEWARE
# ============================================================
# This allows your React frontend to call this API
# CORS = Cross-Origin Resource Sharing

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React default dev server
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        # Add your production domain here when deploying
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# ============================================================
# GLOBAL STATE
# ============================================================
# Store the RAG system instance globally so it persists between requests
# This avoids re-initializing the system for every API call

rag_system: Optional[PersonalizedPropertyRAG] = None


# ============================================================
# STARTUP/SHUTDOWN EVENTS
# ============================================================

@app.on_event("startup")
async def startup_event():
    """
    Initialize the RAG system when the API starts.

    For beginners:
    - @app.on_event("startup") is a decorator
    - This function runs once when the server starts
    - async/await allows handling multiple requests concurrently
    """
    global rag_system

    console.print("\n[bold cyan]Starting Property Loan RAG API...[/bold cyan]")

    try:
        # Create RAG system instance
        rag_system = PersonalizedPropertyRAG()

        # Initialize the system (load data, build vector store)
        console.print("[yellow]Initializing RAG system...[/yellow]")
        success = rag_system.initialize_system()

        if success:
            console.print("[bold green]✓ API ready to accept requests![/bold green]")
            console.print("[cyan]Access API docs at: http://localhost:8000/docs[/cyan]\n")
        else:
            console.print("[bold red]✗ Failed to initialize RAG system[/bold red]")
            rag_system = None

    except Exception as e:
        console.print(f"[bold red]✗ Startup error: {e}[/bold red]")
        rag_system = None


@app.on_event("shutdown")
async def shutdown_event():
    """
    Clean up resources when the API shuts down.
    """
    global rag_system

    console.print("\n[yellow]Shutting down API...[/yellow]")

    if rag_system:
        rag_system.close()
        console.print("[green]✓ Resources cleaned up[/green]\n")


# ============================================================
# API ENDPOINTS
# ============================================================

@app.get("/", tags=["General"])
async def root():
    """
    Root endpoint - basic API information.

    For beginners:
    - @app.get("/") means this handles GET requests to the root URL
    - tags=["General"] groups this endpoint in the documentation
    - async def allows handling multiple requests efficiently
    """
    return {
        "message": "Property Loan RAG API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthCheckResponse, tags=["General"])
async def health_check():
    """
    Health check endpoint to verify the API is working.

    Returns:
        Health status including database and vector store status

    For beginners:
    - response_model tells FastAPI what structure to return
    - This endpoint is useful for monitoring and deployment
    """
    is_ready = rag_system is not None
    db_connected = False
    vector_store_ready = False

    if rag_system:
        # Check database connection
        try:
            cursor = rag_system.db_conn.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
            db_connected = True
        except:
            db_connected = False

        # Check vector store
        vector_store_ready = rag_system.vector_store is not None

    return HealthCheckResponse(
        status="healthy" if is_ready else "initializing",
        timestamp=datetime.now().isoformat(),
        database_connected=db_connected,
        vector_store_initialized=vector_store_ready
    )


@app.post("/query", response_model=QueryResponse, tags=["Queries"])
async def simple_query(request: QueryRequest):
    """
    Handle a simple property query without personalization.

    Example:
        POST /query
        {
            "query": "Show me properties under $1 million"
        }

    Args:
        request: QueryRequest containing the natural language query

    Returns:
        QueryResponse with AI-generated answer and relevant properties

    For beginners:
    - @app.post means this handles POST requests
    - POST is used when sending data to the server
    - The request body is automatically validated by Pydantic
    """
    if not rag_system:
        raise HTTPException(
            status_code=503,  # 503 = Service Unavailable
            detail="RAG system not initialized. Please wait and try again."
        )

    try:
        # Call the RAG system to get an answer
        result = rag_system.simple_query(request.query)

        return QueryResponse(
            answer=result['answer'],
            properties=result['properties'],
            timestamp=result['timestamp']
        )

    except Exception as e:
        console.print(f"[bold red]Error in simple_query: {e}[/bold red]")
        raise HTTPException(
            status_code=500,  # 500 = Internal Server Error
            detail=f"Error processing query: {str(e)}"
        )


@app.post("/query/personalized", response_model=QueryResponse, tags=["Queries"])
async def personalized_query(request: PersonalizedQueryRequest):
    """
    Handle a personalized property query for a specific user.

    This endpoint uses the user's profile, preferences, and interaction
    history to provide tailored recommendations.

    Example:
        POST /query/personalized
        {
            "user_id": 1,
            "query": "I have a family of 8. Which properties would work for us?"
        }

    Args:
        request: PersonalizedQueryRequest with user_id and query

    Returns:
        QueryResponse with personalized AI-generated answer
    """
    if not rag_system:
        raise HTTPException(
            status_code=503,
            detail="RAG system not initialized. Please wait and try again."
        )

    try:
        # Call the RAG system with user personalization
        result = rag_system.query_with_personalization(
            user_id=request.user_id,
            natural_query=request.query
        )

        return QueryResponse(
            answer=result['answer'],
            properties=result['properties'],
            timestamp=result['timestamp'],
            user_id=result['user_id']
        )

    except Exception as e:
        console.print(f"[bold red]Error in personalized_query: {e}[/bold red]")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing personalized query: {str(e)}"
        )


@app.get("/users/{user_id}", response_model=UserProfileResponse, tags=["Users"])
async def get_user_profile(user_id: int):
    """
    Get a user's profile and preferences.

    Example:
        GET /users/1

    Args:
        user_id: The unique identifier for the user (in the URL path)

    Returns:
        UserProfileResponse with user's preferences and information

    For beginners:
    - {user_id} in the path is a "path parameter"
    - It becomes the user_id argument to this function
    - GET is used for retrieving data (doesn't modify anything)
    """
    if not rag_system:
        raise HTTPException(status_code=503, detail="RAG system not initialized")

    try:
        user = rag_system.get_user_profile(user_id)

        if not user:
            raise HTTPException(
                status_code=404,  # 404 = Not Found
                detail=f"User {user_id} not found"
            )

        return UserProfileResponse(**user)

    except HTTPException:
        raise  # Re-raise HTTPException as-is
    except Exception as e:
        console.print(f"[bold red]Error getting user profile: {e}[/bold red]")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/users/{user_id}/interactions", tags=["Users"])
async def get_user_interactions(
    user_id: int,
    limit: int = Query(20, ge=1, le=100, description="Number of interactions to return")
):
    """
    Get a user's recent interactions with properties.

    Example:
        GET /users/1/interactions?limit=10

    Args:
        user_id: The user's unique identifier
        limit: Maximum number of interactions to return (default: 20)

    Returns:
        List of user interactions (views, saves, dismissals, etc.)

    For beginners:
    - Query() defines a query parameter (after ? in the URL)
    - ge=1, le=100 means: greater-or-equal to 1, less-or-equal to 100
    - This validates the input automatically
    """
    if not rag_system:
        raise HTTPException(status_code=503, detail="RAG system not initialized")

    try:
        interactions = rag_system.get_user_interactions(user_id, limit)

        return {
            "user_id": user_id,
            "interactions": interactions,
            "count": len(interactions)
        }

    except Exception as e:
        console.print(f"[bold red]Error getting interactions: {e}[/bold red]")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/users", tags=["Users"])
async def list_users(
    limit: int = Query(20, ge=1, le=100, description="Number of users to return"),
    offset: int = Query(0, ge=0, description="Number of users to skip")
):
    """
    Get a list of all users in the system.

    Example:
        GET /users?limit=10&offset=0

    Args:
        limit: Maximum number of users to return
        offset: Number of users to skip (for pagination)

    Returns:
        List of user profiles

    For beginners:
    - This endpoint supports pagination (limit + offset)
    - Pagination helps handle large datasets efficiently
    """
    if not rag_system:
        raise HTTPException(status_code=503, detail="RAG system not initialized")

    try:
        cursor = rag_system.db_conn.cursor()

        # Get users with pagination
        query = """
            SELECT user_id, email, full_name, family_size,
                   min_budget, max_budget, preferred_bedrooms_min,
                   preferred_bedrooms_max, preferred_cities
            FROM users
            ORDER BY user_id
            LIMIT %s OFFSET %s;
        """
        cursor.execute(query, (limit, offset))
        users = cursor.fetchall()

        # Get total count
        cursor.execute("SELECT COUNT(*) as total FROM users")
        total = cursor.fetchone()[0]

        cursor.close()

        return {
            "users": users,
            "total": total,
            "limit": limit,
            "offset": offset
        }

    except Exception as e:
        console.print(f"[bold red]Error listing users: {e}[/bold red]")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/properties", tags=["Properties"])
async def list_properties(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    city: Optional[str] = Query(None, description="Filter by city"),
    min_price: Optional[float] = Query(None, ge=0, description="Minimum property value"),
    max_price: Optional[float] = Query(None, ge=0, description="Maximum property value"),
    min_bedrooms: Optional[int] = Query(None, ge=0, description="Minimum bedrooms")
):
    """
    Get a list of properties with optional filters.

    Example:
        GET /properties?city=San%20Jose&min_bedrooms=4&limit=10

    Args:
        limit: Maximum number of properties to return
        offset: Number of properties to skip (for pagination)
        city: Filter by city name (optional)
        min_price: Minimum property value (optional)
        max_price: Maximum property value (optional)
        min_bedrooms: Minimum number of bedrooms (optional)

    Returns:
        List of properties matching the filters

    For beginners:
    - Optional[str] means the parameter is optional (can be None)
    - We build a dynamic SQL query based on which filters are provided
    """
    if not rag_system:
        raise HTTPException(status_code=503, detail="RAG system not initialized")

    try:
        cursor = rag_system.db_conn.cursor()

        # Build WHERE clause dynamically based on filters
        where_conditions = ["listing_status = 'available'"]
        params = []

        if city:
            where_conditions.append("city ILIKE %s")  # ILIKE = case-insensitive
            params.append(f"%{city}%")

        if min_price is not None:
            where_conditions.append("property_value >= %s")
            params.append(min_price)

        if max_price is not None:
            where_conditions.append("property_value <= %s")
            params.append(max_price)

        if min_bedrooms is not None:
            where_conditions.append("bedrooms >= %s")
            params.append(min_bedrooms)

        where_clause = " AND ".join(where_conditions)

        # Query properties
        query = f"""
            SELECT property_id, address, city, bedrooms, bathrooms,
                   square_footage, property_value, property_type
            FROM properties
            WHERE {where_clause}
            ORDER BY property_id
            LIMIT %s OFFSET %s;
        """
        params.extend([limit, offset])
        cursor.execute(query, params)
        properties = cursor.fetchall()

        # Get total count with same filters
        count_query = f"SELECT COUNT(*) FROM properties WHERE {where_clause}"
        cursor.execute(count_query, params[:-2])  # Exclude limit/offset
        total = cursor.fetchone()[0]

        cursor.close()

        return {
            "properties": properties,
            "total": total,
            "limit": limit,
            "offset": offset,
            "filters": {
                "city": city,
                "min_price": min_price,
                "max_price": max_price,
                "min_bedrooms": min_bedrooms
            }
        }

    except Exception as e:
        console.print(f"[bold red]Error listing properties: {e}[/bold red]")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    """
    Run the API server directly.

    For beginners:
    - This allows running: python api.py
    - In production, use: uvicorn api:app --host 0.0.0.0 --port 8000
    """
    import uvicorn

    console.print("\n[bold cyan]Starting FastAPI server...[/bold cyan]")
    console.print("[yellow]Visit http://localhost:8000/docs for API documentation[/yellow]\n")

    uvicorn.run(
        "api:app",
        host="0.0.0.0",  # Listen on all network interfaces
        port=8000,
        reload=True,  # Auto-reload on code changes (dev only!)
        log_level="info"
    )
