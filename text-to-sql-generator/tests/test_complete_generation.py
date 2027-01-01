"""Exercise SQL generation and explanation together from start to finish."""

if __name__ == "__main__":
    # Test both chains together

    from src.chains.sql_generation import sql_generation_chain
    from src.chains.explanation_chain import explanation_chain


    # User input
    user_input = {

        "database_schema": """
        users(id, name, age, city)
        """,

        "user_question": """
        Show all users older than 25 living in Pune.
        """

    }

    # Step 1: Generate SQL
    generation_result = sql_generation_chain.invoke(
        user_input
    )


    # Step 2: Generate explanation
    if generation_result.sql_query.strip():

        explanation = explanation_chain.invoke({

            "database_schema": user_input["database_schema"],

            "user_question": user_input["user_question"],

            "sql_query": generation_result.sql_query

        })

    else:

        explanation = (
            "SQL generation was not possible. "
            "Please clarify the missing information."
        )


    # Display final results
    print("\n========== FINAL RESULT ==========")

    print("\nSQL QUERY:")
    print(generation_result.sql_query)

    print("\nEXPLANATION:")
    print(explanation)

    print("\nTABLES USED:")
    print(generation_result.tables_used)

    print("\nCONDITIONS APPLIED:")
    print(generation_result.conditions_applied)
