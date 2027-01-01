"""Compare two repeated requests to demonstrate Redis cache reuse."""

if __name__ == "__main__":

    from src.chains.routing_chain import conditional_sql_chain


    test_input = {
        "database_schema": "users(id, name, age, city)",
        "user_question": "Show all users older than 25."
    }


    print("\n========== FIRST REQUEST ==========")

    result1 = conditional_sql_chain.invoke(test_input)

    print("SQL:", result1.sql_query)
    print("Explanation:", result1.explanation)


    print("\n========== SECOND REQUEST ==========")

    result2 = conditional_sql_chain.invoke(test_input)

    print("SQL:", result2.sql_query)
    print("Explanation:", result2.explanation)


    print("\n========== COMPARISON ==========")

    print(
        "Both results have same SQL:",
        result1.sql_query == result2.sql_query
    )
