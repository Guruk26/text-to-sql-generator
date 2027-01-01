"""Show examples of valid and unsafe SQL being accepted or rejected."""

if __name__ == "__main__":

    from src.guardrails.sql_guardrails import apply_sql_guardrails


    schema = "users(id, name, age, city)"


    # Test 1: Valid SELECT query
    print("\nTEST 1: VALID SQL")

    query1 = "SELECT * FROM users WHERE age > 25;"

    print(apply_sql_guardrails(query1, schema))


    # Test 2: Invalid table
    print("\nTEST 2: INVALID TABLE")

    query2 = "SELECT * FROM customers;"

    print(apply_sql_guardrails(query2, schema))


    # Test 3: Invalid column
    print("\nTEST 3: INVALID COLUMN")

    query3 = "SELECT email FROM users;"

    print(apply_sql_guardrails(query3, schema))


    # Test 4: DELETE query
    print("\nTEST 4: UNSAFE DELETE QUERY")

    query4 = "DELETE FROM users WHERE id = 1;"

    print(apply_sql_guardrails(query4, schema))


    # Test 5: Invalid SQL syntax
    print("\nTEST 5: INVALID SQL SYNTAX")

    query5 = "SELECT FROM WHERE users"

    print(apply_sql_guardrails(query5, schema))


    # Test 6: Multiple SQL statements
    print("\nTEST 6: MULTIPLE SQL STATEMENTS")

    query6 = "SELECT * FROM users; DROP TABLE users;"

    print(apply_sql_guardrails(query6, schema))
