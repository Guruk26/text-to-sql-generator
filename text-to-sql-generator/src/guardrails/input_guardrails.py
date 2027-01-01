
"""Validate input types and length limits before the AI workflow starts."""

def validate_user_input(database_schema, user_question):
    """
    Validate the user's input before processing.
    """

    if not isinstance(database_schema, str):
        return False, "Database schema must be text."

    if not isinstance(user_question, str):
        return False, "User question must be text."

    if not database_schema.strip():
        return False, "Database schema cannot be empty."

    if not user_question.strip():
        return False, "User question cannot be empty."

    if len(database_schema) > 20000:
        return False, "Database schema is too large."

    if len(user_question) > 2000:
        return False, "User question is too long."

    return True, "Input validation successful."
