"""Run individual Gemini analysis tasks for schema, intent, ambiguity and compatibility."""

# 1. Implement Schema Analysis Chain
# This chain identifies the database structure supplied by the user.

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm


# 1. Schema Analysis Prompt
schema_prompt = ChatPromptTemplate.from_messages([

    ("system", """
    You are an expert database schema analyst.

    Analyse only the database schema provided by the user.

    Identify:
    1. Available table names.
    2. Columns belonging to each table.
    3. Explicitly provided data types.
    4. Explicitly provided relationships.

    Rules:
    - Never invent tables.
    - Never invent columns.
    - Never assume relationships.
    - Mention information that is missing.
    """),

    ("human", """
    DATABASE SCHEMA:

    {database_schema}

    Analyse this database schema.
    """)
])


# Create Schema Analysis Chain
schema_chain = (
    schema_prompt
    | llm
    | StrOutputParser()
)

print("Schema Analysis Chain created!")


# 2. Implement Question Intent Analysis Chain
# This chain understands exactly what the user wants.

# 2. Question Intent Analysis Prompt
intent_prompt = ChatPromptTemplate.from_messages([

    ("system", """
    You are a natural-language database query analyst.

    Understand the user's database query requirement.

    Identify:
    1. Requested information.
    2. Required tables and columns.
    3. Filtering conditions.
    4. Sorting requirements.
    5. Grouping requirements.
    6. Aggregation requirements.

    Rules:
    - Do not invent missing schema details.
    - Do not assume undefined conditions.
    - Clearly identify what the user wants.
    """),

    ("human", """
    DATABASE SCHEMA:

    {database_schema}

    USER QUESTION:

    {user_question}

    Analyse the user's intent.
    """)
])


# Create Intent Analysis Chain
intent_chain = (
    intent_prompt
    | llm
    | StrOutputParser()
)

print("Intent Analysis Chain created!")

# 3. Implement Ambiguity Analysis Chain
# This chain identifies unclear questions.

# 3. Ambiguity Analysis Prompt
ambiguity_prompt = ChatPromptTemplate.from_messages([

    ("system", """
    You are an ambiguity detection analyst.

    Identify unclear or incomplete parts of database questions.

    Check for:
    1. Undefined terms.
    2. Missing date ranges.
    3. Unclear sorting requirements.
    4. Missing thresholds.
    5. Multiple possible interpretations.

    Rules:
    - Never guess what the user means.
    - Never invent missing information.
    - Clearly identify what clarification is needed.
    - If the question is clear, state that no ambiguity was found.
    """),

    ("human", """
    DATABASE SCHEMA:

    {database_schema}

    USER QUESTION:

    {user_question}

    Identify ambiguities.
    """)
])


# Create Ambiguity Analysis Chain
ambiguity_chain = (
    ambiguity_prompt
    | llm
    | StrOutputParser()
)

print("Ambiguity Analysis Chain created!")


# 4. Implement Schema Compatibility Analysis Chain
# This chain checks whether the user's request can be answered using the provided schema.


# 4. Schema Compatibility Prompt
compatibility_prompt = ChatPromptTemplate.from_messages([

    ("system", """
    You are a database schema compatibility analyst.

    Determine whether a user's question can be answered
    using only the supplied database schema.

    Check:
    1. Are requested tables available?
    2. Are requested columns available?
    3. Are required relationships explicitly provided?
    4. Is the requested information supported by the schema?

    Rules:
    - Never invent tables or columns.
    - Never assume relationships.
    - Flag missing schema information.
    - Do not generate SQL.
    """),

    ("human", """
    DATABASE SCHEMA:

    {database_schema}

    USER QUESTION:

    {user_question}

    Check schema compatibility.
    """)
])


# Create Schema Compatibility Chain
compatibility_chain = (
    compatibility_prompt
    | llm
    | StrOutputParser()
)

print("Schema Compatibility Chain created!")