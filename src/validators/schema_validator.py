"""Verify that SQL table and column references exist in the supplied schema."""

import re
import sqlglot
from sqlglot import exp
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer.scope import traverse_scope


def extract_schema(database_schema):
    """
    Extract table names and column names
    from a simple schema format.

    Supported example:
    users(id, name, age, city)
    orders(id, user_id, amount)
    """

    schema = {}

    pattern = r"(\w+)\s*\(([^)]*)\)"

    matches = re.findall(pattern, database_schema)

    for table_name, columns_text in matches:

        columns = [
            column.strip().split()[0]
            for column in columns_text.split(",")
            if column.strip()
        ]

        schema[table_name.lower()] = {
            column.lower() for column in columns
        }

    return schema


def validate_schema(sql_query, database_schema):
    """
    Check whether SQL references tables and columns
    present in the supplied schema.
    """

    try:
        schema = extract_schema(database_schema)

        if not schema:
            return False, "Unable to understand the supplied schema."

        parsed = sqlglot.parse_one(sql_query)

        # Resolve aliases and CTEs in their own scope.
        for scope in traverse_scope(parsed):
            for source in scope.sources.values():
                if isinstance(source, exp.Table):
                    if source.db or source.catalog or source.name.lower() not in schema:
                        return False, f"Unknown table: {source.sql()}"

        qualify(
            parsed,
            schema={table: {column: "UNKNOWN" for column in columns}
                    for table, columns in schema.items()},
            validate_qualify_columns=True,
            quote_identifiers=False,
            identify=False,
        )

        return True, "Schema validation passed."

    except Exception as error:
        return False, f"Schema validation failed: {error}"
