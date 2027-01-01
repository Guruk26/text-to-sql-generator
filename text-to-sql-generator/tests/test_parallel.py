"""Demonstrate the parallel schema, intent, ambiguity and compatibility analysis."""

if __name__ == "__main__":
    # Testing parallel execution
    from src.chains.parallel_analysis import (
        parallel_analysis_chain
    )


    # Sample user input
    sample_input = {

        "database_schema": """
        users(id, name, age, city)
        """,

        "user_question": """
        Show all users older than 25 living in Pune.
        """

    }


    # Execute all analysis chains together
    parallel_result = parallel_analysis_chain.invoke(
        sample_input
    )


    print("Parallel Analysis Completed Successfully!")


    print("\n========== PARALLEL ANALYSIS RESULTS ==========")


    print("\n1. SCHEMA ANALYSIS")
    print(parallel_result["schema_analysis"])


    print("\n2. INTENT ANALYSIS")
    print(parallel_result["intent_analysis"])


    print("\n3. AMBIGUITY ANALYSIS")
    print(parallel_result["ambiguity_analysis"])


    print("\n4. SCHEMA COMPATIBILITY")
    print(parallel_result["compatibility_analysis"])


    print("\n5. ORIGINAL INPUT")
    print(parallel_result["original_input"])
