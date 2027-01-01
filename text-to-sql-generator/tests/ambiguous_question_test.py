"""Demonstrate ambiguity and compatibility results for an unclear question."""

if __name__ == "__main__":
    from src.chains.parallel_analysis import (
        parallel_analysis_chain
    )

    ambiguous_input = {

        "database_schema": "users(id, name, age, city)",

        "user_question": "Show recent users."

    }


    ambiguous_result = parallel_analysis_chain.invoke(
        ambiguous_input
    )


    print("\nAMBIGUITY RESULT:")
    print(ambiguous_result["ambiguity_analysis"])


    print("\nCOMPATIBILITY RESULT:")
    print(ambiguous_result["compatibility_analysis"])
