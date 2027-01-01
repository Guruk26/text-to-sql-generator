
"""Expose the single public function that runs the complete Text-to-SQL workflow."""

from src.chains.routing_chain import conditional_sql_chain

from src.guardrails.input_guardrails import validate_user_input

from src.prompts.output_schema import SQLResponse
from src.observability.langfuse_client import (
    langfuse_handler,
    langfuse_client
)

def run_text_to_sql(database_schema, user_question):
    """
    Main Text-to-SQL application function.

    Connects input validation, conditional routing,
    SQL generation and guardrails.
    """

    # Step 1: Validate input
    is_valid, message = validate_user_input(
        database_schema,
        user_question
    )

    if not is_valid:
        return SQLResponse(
            sql_query="",
            explanation=message,
            tables_used=[],
            conditions_applied=[]
        )

    # Step 2: Prepare input
    user_input = {
        "database_schema": database_schema.strip(),
        "user_question": user_question.strip()
    }

    # Routing already checks schema compatibility and ambiguity.
    config = {}

    if langfuse_handler is not None:
        config["callbacks"] = [langfuse_handler]

    # Execute conditional SQL workflow
    final_result = conditional_sql_chain.invoke(
        user_input,
        config=config
    )

    return final_result
