"""Combine SQL syntax checks and supplied-schema checks before returning SQL."""

from src.validators.sql_validator import validate_sql
from src.validators.schema_validator import validate_schema


def apply_sql_guardrails(sql_query, database_schema):
    """
    Apply all SQL safety checks before returning SQL.
    """

    # Check 1: Basic SQL validation
    sql_valid, sql_message = validate_sql(sql_query)

    if not sql_valid:
        return False, sql_message

    # Check 2: Schema validation
    schema_valid, schema_message = validate_schema(
        sql_query,
        database_schema
    )

    if not schema_valid:
        return False, schema_message

    return True, "All SQL guardrails passed."
