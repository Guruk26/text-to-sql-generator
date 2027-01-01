"""Check the general SQL prompt chain and structured output parser."""

if __name__ == "__main__":

    from config import llm

    from src.prompts.sql_prompt import (
        sql_prompt,
        output_parser
    )

    # Connect prompt, LLM and parser
    sql_chain = (
        sql_prompt
        | llm
        | output_parser
    )

    test_input = {
        "database_schema": "users(id, name, age, city)",
        "user_question": "Show all users older than 25"
    }

    # Execute chain
    result = sql_chain.invoke(test_input)

    print("\nSQL QUERY:")
    print(result.sql_query)

    print("\nEXPLANATION:")
    print(result.explanation)

    print("\nTABLES USED:")
    print(result.tables_used)

    print("\nCONDITIONS APPLIED:")
    print(result.conditions_applied)
