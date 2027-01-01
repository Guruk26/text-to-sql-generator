"""Exercise clear, ambiguous and schema-missing questions through routing."""

if __name__ == "__main__":

    from src.chains.routing_chain import conditional_sql_chain


    # Test 1: Clear question
    clear_input = {
        "database_schema": "users(id, name, age, city)",
        "user_question": "Show all users older than 25."
    }

    print("\n========== TEST 1: CLEAR QUESTION ==========")

    result1 = conditional_sql_chain.invoke(clear_input)

    print("SQL:", result1.sql_query)
    print("Explanation:", result1.explanation)
    print("Tables:", result1.tables_used)
    print("Conditions:", result1.conditions_applied)


    # Test 2: Ambiguous question
    ambiguous_input = {
        "database_schema": "users(id, name, age, city)",
        "user_question": "Show recent users."
    }

    print("\n========== TEST 2: AMBIGUOUS QUESTION ==========")

    result2 = conditional_sql_chain.invoke(ambiguous_input)

    print("SQL:", result2.sql_query)
    print("Explanation:", result2.explanation)
    print("Tables:", result2.tables_used)
    print("Conditions:", result2.conditions_applied)


    # Test 3: Missing column
    missing_schema_input = {
        "database_schema": "users(id, name, age)",
        "user_question": "Show all users with their email addresses."
    }

    print("\n========== TEST 3: MISSING COLUMN ==========")

    result3 = conditional_sql_chain.invoke(missing_schema_input)

    print("SQL:", result3.sql_query)
    print("Explanation:", result3.explanation)
    print("Tables:", result3.tables_used)
    print("Conditions:", result3.conditions_applied)
