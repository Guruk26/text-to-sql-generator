"""Create simple, user-friendly explanations for validated SQL queries."""

# Create the SQL Explanation Chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm


# Explanation prompt
explanation_prompt = ChatPromptTemplate.from_messages([

    ("system", """
    You are an expert SQL explanation assistant.

    Explain SQL queries in simple language
    so that non-technical business users
    can understand them.

    Rules:

    1. Explain what information the query retrieves.
    2. Explain filtering conditions.
    3. Explain sorting or grouping if present.
    4. Do not add conditions that are not present.
    5. Do not change the meaning of the SQL query.
    6. Do not invent database information.
    7. Keep the explanation concise and clear.
    """),

    ("human", """
    DATABASE SCHEMA:

    {database_schema}

    USER QUESTION:

    {user_question}

    GENERATED SQL:

    {sql_query}

    Explain this SQL query.
    """)
])


# Create explanation chain
explanation_chain = (
    explanation_prompt
    | llm
    | StrOutputParser()
)


print("SQL Explanation Chain created successfully!")