"""Generate SQL for a single sample question and print structured fields."""

if __name__ == "__main__":
    # Test the SQL Generation Chain
    from src.chains.sql_generation import sql_generation_chain


    # Sample input
    test_input = {

        "database_schema": """
        users(id, name, age, city)
        """,

        "user_question": """
        Show all users older than 25 living in Pune.
        """

    }


    # Generate SQL
    result = sql_generation_chain.invoke(test_input)


    # Display output
    print("\nGENERATED SQL:")
    print(result.sql_query)

    print("\nTABLES USED:")
    print(result.tables_used)

    print("\nCONDITIONS APPLIED:")
    print(result.conditions_applied)
