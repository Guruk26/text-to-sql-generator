
"""Command-line entry point for the Text-to-SQL application."""

from src.chains.main_chain import run_text_to_sql

from src.observability.langfuse_client import langfuse_client


def main():
    """Collect schema and question text, then print the final result."""

    print("=" * 55)
    print("       AI-POWERED TEXT-TO-SQL GENERATOR")
    print("=" * 55)

    print("\nEnter your database schema:")

    database_schema = input("> ")

    print("\nEnter your question:")

    user_question = input("> ")

    print("\nProcessing your request...\n")

    try:

        result = run_text_to_sql(
            database_schema,
            user_question
        )

        print("\n========== FINAL RESULT ==========")

        print("\nSQL QUERY:")
        print(result.sql_query)

        print("\nEXPLANATION:")
        print(result.explanation)

        print("\nTABLES USED:")
        print(result.tables_used)

        print("\nCONDITIONS APPLIED:")
        print(result.conditions_applied)

    except Exception as error:

        print("\nApplication error:", error)

        print("Please check the input and try again.")

    finally:

        if langfuse_client is not None:
            langfuse_client.flush()


if __name__ == "__main__":
    main()
