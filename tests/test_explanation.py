"""Demonstrate a simple-language explanation for a generated SQL query."""

if __name__ == "__main__":
    # Testing the Explanation Chain
    from src.chains.explanation_chain import explanation_chain


    test_input = {

        "database_schema": "users(id, name, age, city)",

        "user_question": "Show all users older than 25 living in Pune.",

        "sql_query": """
        SELECT *
        FROM users
        WHERE age > 25 AND city = 'Pune';
        """

    }


    result = explanation_chain.invoke(test_input)


    print("\nSQL EXPLANATION:")
    print(result)
