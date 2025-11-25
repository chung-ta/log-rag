"""
============================================================
Property Loan RAG System - Query Examples
============================================================

This file demonstrates various ways to query the Property Loan RAG system.
Perfect for beginners to learn how to use the system!

Each example is self-contained and demonstrates a different use case.

To run this file:
    python query_examples.py

Make sure you've:
1. Started the database: docker-compose up -d
2. Created the schema: psql -h localhost -p 5432 -U postgres -d loandb -f schema.sql
3. Generated test data: python generate_test_data.py
4. Created .env file with your OpenAI API key

"""

# Import our RAG system
from loan_rag_system import PersonalizedPropertyRAG, console
import sys


def example_1_simple_queries():
    """
    Example 1: Simple General Queries

    These queries don't require user personalization.
    Good for:
    - Market research
    - General property searches
    - Getting overview information
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 1: Simple General Queries[/bold cyan]")
    console.print("="*70 + "\n")

    # Create and initialize the RAG system
    rag = PersonalizedPropertyRAG()

    console.print("[yellow]Initializing system (this may take a minute)...[/yellow]")
    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Query 1: Budget-based search
    console.print("\n[bold]Query 1: Budget-Based Search[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("Show me all properties under $800,000")
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 2: Feature-based search
    console.print("\n[bold]Query 2: Feature-Based Search[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("I want a house with a pool and a big yard")
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 3: Location-based search
    console.print("\n[bold]Query 3: Location-Based Search[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("What properties are available in San Jose?")
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 4: Comparison query
    console.print("\n[bold]Query 4: Market Comparison[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("Compare properties in San Jose vs Palo Alto")
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def example_2_personalized_queries():
    """
    Example 2: Personalized Queries for Specific Users

    These queries use user profiles to provide tailored recommendations.
    The system considers:
    - User's budget
    - Family size
    - Must-have features
    - Past interactions
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 2: Personalized Queries[/bold cyan]")
    console.print("="*70 + "\n")

    rag = PersonalizedPropertyRAG()

    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Query for User 1 (typically a large family in test data)
    console.print("\n[bold]Query 1: Large Family (User ID: 1)[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=1,
        natural_query="I have a large family. Show me properties that would work for us."
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query for User 6 (typically budget-conscious in test data)
    console.print("\n[bold]Query 2: Budget-Conscious Buyer (User ID: 6)[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=6,
        natural_query="What's the best value property within my budget?"
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query for User 11 (typically prioritizes schools in test data)
    console.print("\n[bold]Query 3: Family Focused on Schools (User ID: 11)[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=11,
        natural_query="My kids' education is my top priority. What do you recommend?"
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def example_3_complex_queries():
    """
    Example 3: Complex Multi-Factor Queries

    These demonstrate the AI's ability to understand complex requirements
    with multiple constraints and trade-offs.
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 3: Complex Multi-Factor Queries[/bold cyan]")
    console.print("="*70 + "\n")

    rag = PersonalizedPropertyRAG()

    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Complex Query 1: Multiple requirements
    console.print("\n[bold]Query 1: Multiple Specific Requirements[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=1,
        natural_query="""
        I need at least 5 bedrooms, good schools (8+ rating),
        a home office for remote work, and outdoor space for the kids.
        I can stretch my budget a bit if the property checks all boxes.
        What do you recommend?
        """
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Complex Query 2: Trade-offs
    console.print("\n[bold]Query 2: Understanding Trade-offs[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=6,
        natural_query="""
        I'm torn between getting more space and staying in my budget.
        Should I consider properties slightly above my max budget if they
        offer significantly more value? Or should I stick to my budget
        and compromise on size?
        """
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Complex Query 3: Future planning
    console.print("\n[bold]Query 3: Future-Proofing[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=16,
        natural_query="""
        I'm a first-time buyer. I don't have kids yet but plan to start
        a family in 2-3 years. Should I buy something bigger now, or
        start smaller and upgrade later? What properties would work both
        now and in the future?
        """
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def example_4_property_comparison():
    """
    Example 4: Direct Property Comparisons

    Ask the AI to compare specific aspects of properties.
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 4: Property Comparisons[/bold cyan]")
    console.print("="*70 + "\n")

    rag = PersonalizedPropertyRAG()

    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Comparison Query 1: City comparison
    console.print("\n[bold]Query 1: City-to-City Comparison[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        Compare properties in San Jose vs Fremont.
        What are the price differences and what do I get for my money in each city?
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Comparison Query 2: Feature trade-offs
    console.print("\n[bold]Query 2: Feature Trade-offs[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        Compare 4-bedroom houses with pools vs 5-bedroom houses without pools.
        Which offers better value?
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def example_5_neighborhood_analysis():
    """
    Example 5: Neighborhood and Lifestyle Queries

    Focus on neighborhood characteristics and lifestyle fit.
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 5: Neighborhood & Lifestyle Analysis[/bold cyan]")
    console.print("="*70 + "\n")

    rag = PersonalizedPropertyRAG()

    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Query 1: School focus
    console.print("\n[bold]Query 1: School-Focused Search[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        Show me neighborhoods with the best schools (rating 9+).
        What properties are available there?
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 2: Walkability focus
    console.print("\n[bold]Query 2: Walkable Neighborhoods[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        I want to live in a walkable neighborhood with good transit access.
        What properties fit this lifestyle?
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 3: Safety and crime
    console.print("\n[bold]Query 3: Safety-Focused Search[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        Safety is my top concern. Show me properties in neighborhoods
        with low crime rates.
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def example_6_investment_questions():
    """
    Example 6: Investment and Financial Queries

    Ask about financial aspects, ROI, and investment potential.
    """
    console.print("\n" + "="*70)
    console.print("[bold cyan]EXAMPLE 6: Investment & Financial Analysis[/bold cyan]")
    console.print("="*70 + "\n")

    rag = PersonalizedPropertyRAG()

    if not rag.initialize_system():
        console.print("[bold red]Failed to initialize. Exiting.[/bold red]")
        return

    # Query 1: Market trends
    console.print("\n[bold]Query 1: Market Trends[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        Which neighborhoods have 'rising' or 'hot' market trends?
        These would be good investment opportunities.
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 2: Best value
    console.print("\n[bold]Query 2: Best Value Analysis[/bold]")
    console.print("-" * 70)
    result = rag.simple_query("""
        What properties offer the best value in terms of
        square footage per dollar?
    """)
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Query 3: Personalized affordability
    console.print("\n[bold]Query 3: Personalized Affordability (User ID: 1)[/bold]")
    console.print("-" * 70)
    result = rag.query_with_personalization(
        user_id=1,
        natural_query="""
        Based on my income and down payment, what are my realistic
        monthly payments? Show me properties I can actually afford
        without being house-poor.
        """
    )
    console.print(f"[green]Answer:[/green]\n{result['answer']}\n")

    # Clean up
    rag.close()


def run_all_examples():
    """
    Run all examples in sequence.

    WARNING: This will take several minutes and make many API calls to OpenAI!
    Each example initializes the system separately for clarity.
    """
    console.print("\n[bold magenta]" + "="*70)
    console.print("Running ALL Query Examples")
    console.print("="*70 + "[/bold magenta]\n")

    console.print("[yellow]⚠️  Warning: This will make many OpenAI API calls![/yellow]")
    console.print("[yellow]⚠️  Estimated cost: $0.50 - $2.00 depending on models used[/yellow]\n")

    try:
        example_1_simple_queries()
        example_2_personalized_queries()
        example_3_complex_queries()
        example_4_property_comparison()
        example_5_neighborhood_analysis()
        example_6_investment_questions()

        console.print("\n[bold green]✓✓✓ All examples completed successfully! ✓✓✓[/bold green]\n")

    except Exception as e:
        console.print(f"\n[bold red]Error running examples: {e}[/bold red]\n")
        import traceback
        console.print(traceback.format_exc())


def run_single_example():
    """
    Interactive mode: Let user choose which example to run.
    """
    console.print("\n[bold cyan]Property Loan RAG - Query Examples[/bold cyan]")
    console.print("="*70 + "\n")

    console.print("Choose an example to run:\n")
    console.print("1. Simple General Queries")
    console.print("2. Personalized Queries")
    console.print("3. Complex Multi-Factor Queries")
    console.print("4. Property Comparisons")
    console.print("5. Neighborhood & Lifestyle Analysis")
    console.print("6. Investment & Financial Analysis")
    console.print("7. Run ALL Examples (costs $$)")
    console.print("0. Exit\n")

    try:
        choice = input("Enter your choice (0-7): ").strip()

        if choice == "1":
            example_1_simple_queries()
        elif choice == "2":
            example_2_personalized_queries()
        elif choice == "3":
            example_3_complex_queries()
        elif choice == "4":
            example_4_property_comparison()
        elif choice == "5":
            example_5_neighborhood_analysis()
        elif choice == "6":
            example_6_investment_questions()
        elif choice == "7":
            confirm = input("\n⚠️  This will make many API calls. Continue? (yes/no): ").strip().lower()
            if confirm == "yes":
                run_all_examples()
            else:
                console.print("\n[yellow]Cancelled.[/yellow]")
        elif choice == "0":
            console.print("\n[yellow]Exiting...[/yellow]\n")
            sys.exit(0)
        else:
            console.print("\n[red]Invalid choice. Please enter 0-7.[/red]")

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user. Exiting...[/yellow]\n")
        sys.exit(0)


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    """
    Main entry point for the examples script.

    You can run this in two ways:
    1. Interactive mode (default): python query_examples.py
    2. Run all examples: python query_examples.py --all
    3. Run specific example: python query_examples.py --example 1
    """

    # Check if running with command-line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--all":
            run_all_examples()
        elif sys.argv[1] == "--example" and len(sys.argv) > 2:
            example_num = sys.argv[2]
            if example_num == "1":
                example_1_simple_queries()
            elif example_num == "2":
                example_2_personalized_queries()
            elif example_num == "3":
                example_3_complex_queries()
            elif example_num == "4":
                example_4_property_comparison()
            elif example_num == "5":
                example_5_neighborhood_analysis()
            elif example_num == "6":
                example_6_investment_questions()
            else:
                console.print(f"[red]Invalid example number: {example_num}[/red]")
                console.print("Valid options: 1-6")
        else:
            console.print("[red]Invalid arguments.[/red]")
            console.print("\nUsage:")
            console.print("  python query_examples.py              # Interactive mode")
            console.print("  python query_examples.py --all        # Run all examples")
            console.print("  python query_examples.py --example 1  # Run specific example")
    else:
        # Interactive mode
        run_single_example()
