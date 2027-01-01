"""Verify SQL syntax and ensure that only a single read-only SELECT is accepted."""

import sqlglot
from sqlglot import exp


def validate_sql_syntax(sql_query):
    """
    Check whether SQL syntax is valid.
    """

    try:
        parsed = sqlglot.parse(sql_query)

        if not parsed or any(statement is None for statement in parsed):
            return False, "SQL query is empty or invalid."

        return True, "SQL syntax is valid."

    except Exception as error:
        return False, f"Invalid SQL syntax: {error}"


def validate_select_only(sql_query):
    """
    Allow SELECT queries only.
    """

    try:
        statements = sqlglot.parse(sql_query)

        if len(statements) != 1:
            return False, "Only one SQL statement is allowed."

        parsed = statements[0]

        if not isinstance(parsed, exp.Query):
            return False, "Only SELECT queries are allowed."

        if any(isinstance(node, (exp.DML, exp.DDL, exp.Into, exp.Command))
               for node in parsed.walk()):
            return False, "Only read-only SELECT queries are allowed."

        if any(not select.expressions for select in parsed.find_all(exp.Select)):
            return False, "SELECT must include at least one expression."

        return True, "SELECT-only validation passed."

    except Exception as error:
        return False, f"SQL validation failed: {error}"


def validate_sql(sql_query):
    """
    Run the basic SQL validation checks.
    """

    if not sql_query or not sql_query.strip():
        return False, "SQL query is empty."

    syntax_valid, syntax_message = validate_sql_syntax(sql_query)

    if not syntax_valid:
        return False, syntax_message

    select_valid, select_message = validate_select_only(sql_query)

    if not select_valid:
        return False, select_message

    return True, "SQL passed basic validation."
