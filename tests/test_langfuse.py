"""Run the complete chain with optional Langfuse callback tracing."""

if __name__ == "__main__":

    from src.chains.routing_chain import conditional_sql_chain

    from src.observability.langfuse_client import (
        langfuse_handler,
        langfuse_client
    )


    test_input = {
        "database_schema": "users(id, name, age, city)",
        "user_question": "Show all users older than 25."
    }


    # Attach Langfuse callback if configured
    chain_config = {}

    if langfuse_handler is not None:
        chain_config["callbacks"] = [langfuse_handler]


    try:

        print("Running Text-to-SQL application...")

        result = conditional_sql_chain.invoke(
            test_input,
            config=chain_config
        )

        print("\nSQL QUERY:")
        print(result.sql_query)

        print("\nEXPLANATION:")
        print(result.explanation)

        print("\nTABLES:")
        print(result.tables_used)

        print("\nCONDITIONS:")
        print(result.conditions_applied)

    finally:

        # Send pending events to Langfuse
        if langfuse_client is not None:
            langfuse_client.flush()
