
"""Define Pydantic models for routing decisions and final application responses."""

from pydantic import BaseModel, Field
from typing import List


# Final application response
class SQLResponse(BaseModel):

    sql_query: str = Field(
        description="Generated SQL query. Empty if clarification is required."
    )

    explanation: str = Field(
        description="Explanation of the generated SQL or missing information."
    )

    tables_used: List[str] = Field(
        description="Tables used in the SQL query."
    )

    conditions_applied: List[str] = Field(
        description="Conditions applied in the SQL query."
    )


# Intermediate SQL generation response
class SQLGenerationResult(BaseModel):

    sql_query: str = Field(
        description="Generated SELECT SQL query."
    )

    tables_used: List[str] = Field(
        description="Tables referenced in the query."
    )

    conditions_applied: List[str] = Field(
        description="Conditions used in the query."
    )

# Create the routing output schema

class RoutingDecision(BaseModel):
    schema_compatible: bool = Field(
        description="True if the provided schema contains the information needed to answer the question."
    )

    is_ambiguous: bool = Field(
        description="True if the user question has multiple possible meanings or missing requirements."
    )

    clarification_needed: str = Field(
        description="Explain what information is missing or unclear. Empty if no clarification is needed."
    )

    missing_items: List[str] = Field(
        description="List missing tables, columns, relationships, or business definitions. Empty if none."
    )
