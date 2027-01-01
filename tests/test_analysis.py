"""Run the four individual Gemini analysis chains on a sample question."""

if __name__ == "__main__":

    from src.chains.analysis_chains import (
        schema_chain,
        intent_chain,
        ambiguity_chain,
        compatibility_chain
    )


    # Sample input
    sample_input = {

        "database_schema": """
        users(id, name, age, city)
        """,

        "user_question": """
        Show all users older than 25 living in Pune.
        """
    }


    # Execute individual chains
    schema_result = schema_chain.invoke(sample_input)

    intent_result = intent_chain.invoke(sample_input)

    ambiguity_result = ambiguity_chain.invoke(sample_input)

    compatibility_result = compatibility_chain.invoke(sample_input)


    # Display results
    print("\n1. SCHEMA ANALYSIS")
    print(schema_result)

    print("\n2. INTENT ANALYSIS")
    print(intent_result)

    print("\n3. AMBIGUITY ANALYSIS")
    print(ambiguity_result)

    print("\n4. SCHEMA COMPATIBILITY")
    print(compatibility_result)
