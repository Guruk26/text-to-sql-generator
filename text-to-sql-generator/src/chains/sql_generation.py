"""Convert an analyzed question and schema into one structured SQL response."""

# Create the SQL Generation Chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from config import llm

from src.prompts.output_schema import SQLGenerationResult


# Create Pydantic output parser
sql_generation_parser = PydanticOutputParser(
    pydantic_object=SQLGenerationResult
)


# SQL generation system prompt
sql_generation_system = """
You are an expert Text-to-SQL generator.

Your task is to convert a natural-language question
into a SQL SELECT query.

STRICT RULES:

1. Use only the supplied database schema.
2. Never invent table names.
3. Never invent column names.
4. Never assume missing relationships.
5. Do not assume missing business requirements.
6. Generate only SELECT queries.
7. Never generate INSERT, UPDATE or DELETE.
8. Never generate DROP, ALTER or CREATE.
9. If the question is ambiguous, return an empty SQL query.
10. If required schema information is missing, return an empty SQL query.
11. List the tables used.
12. List all filtering conditions applied.
13. Do not invent conditions.

Return the response using the required Pydantic format.

{format_instructions}
"""


# Human prompt
sql_generation_human = """
DATABASE SCHEMA:

{database_schema}


USER QUESTION:

{user_question}


Generate the appropriate SQL query.
"""


# Create prompt template
sql_generation_prompt = ChatPromptTemplate.from_messages([
    ("system", sql_generation_system),
    ("human", sql_generation_human)
]).partial(
    format_instructions=
    sql_generation_parser.get_format_instructions()
)


# Create SQL generation chain
sql_generation_chain = (
    sql_generation_prompt
    | llm
    | sql_generation_parser
)


print("SQL Generation Chain created successfully!")
