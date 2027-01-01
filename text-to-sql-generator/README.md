---
title: Text-to-SQL Generator
emoji: 🧠
colorFrom: blue
colorTo: green
sdk: gradio
app_file: app.py
python_version: "3.11"
pinned: false
---

# AI-Powered Text-to-SQL Generator

## Overview

The Text-to-SQL Generator is a Python application that converts a plain-English database question into a read-only SQL query. The user provides:

1. A database schema, such as `users(id, name, age, city)`.
2. A question, such as `Show all users older than 25 living in Pune.`

The application uses Google Gemini through LangChain, then checks the generated SQL before returning it. It **does not connect to a database and does not execute the SQL**.

Example result:

```sql
SELECT *
FROM users
WHERE age > 25 AND city = 'Pune';
```

## What the Project Does

- Converts natural-language questions into SQL `SELECT` queries.
- Supports schemas with one or more tables.
- Detects unclear questions and asks for clarification.
- Refuses requests for missing tables or columns.
- Blocks unsafe SQL such as `INSERT`, `UPDATE`, `DELETE`, `DROP`, and `ALTER`.
- Explains the generated SQL in simple language.
- Caches successful results in Redis when Redis is configured.
- Records application traces in Langfuse when credentials are configured.
- Provides both a command-line interface and a Gradio web interface.

## Architecture and Flowchart

The complete architecture and request flow are shown in [docs/project_flow_and_architecture.png](docs/project_flow_and_architecture.png).

The main flow is:

```text
User input
  -> Command-line or Gradio interface
  -> Input validation
  -> Routing and ambiguity check
  -> Cache lookup
  -> SQL generation
  -> SQL syntax and read-only checks
  -> Table and column schema checks
  -> Simple-language explanation
  -> Final structured result
```

If a question is unclear or its required table or column is missing, the application returns an explanation and an empty SQL query instead of guessing.

## Project Structure

```text
text-to-sql-generator/
|-- app.py                         # Gradio deployment entry point
|-- main.py                        # Command-line application
|-- gradio_app.py                  # Gradio web application
|-- config.py                      # Environment settings and Gemini model setup
|-- requirements.txt               # Python dependencies
|-- src/
|   |-- chains/
|   |   |-- main_chain.py          # Main application entry function
|   |   |-- routing_chain.py       # Routing, cache, SQL and explanation workflow
|   |   |-- sql_generation.py      # Generates the SQL query
|   |   |-- explanation_chain.py   # Creates a simple SQL explanation
|   |   |-- analysis_chains.py     # Individual analysis prompts
|   |   `-- parallel_analysis.py   # Runs four analysis checks together
|   |-- guardrails/
|   |   |-- input_guardrails.py    # Validates user input
|   |   `-- sql_guardrails.py      # Applies SQL and schema safety checks
|   |-- validators/
|   |   |-- sql_validator.py       # Checks SQL syntax and read-only behavior
|   |   `-- schema_validator.py    # Checks table and column names
|   |-- cache/redis_cache.py       # Redis cache key and read/write functions
|   |-- observability/langfuse_client.py # Optional Langfuse tracing
|   `-- prompts/
|       |-- sql_prompt.py          # General SQL prompt
|       `-- output_schema.py       # Pydantic result structures
|-- tests/                         # Validation and manual integration tests
|-- evaluation/                    # Accuracy, consistency, token and Redis checks
`-- docs/                          # Project diagrams and documentation images
```

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer recommended
- A Google Gemini API key
- Optional: Redis server
- Optional: Langfuse account and API keys

## Installation

1. Open a terminal in the project folder.

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows:

```bash
.venv\Scripts\activate
```

4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Create the local environment file:

```bash
copy .env.example .env
```

6. Open `.env` and add your values.

## Environment Variables

| Variable | Required | Purpose |
|---|---:|---|
| `GOOGLE_API_KEY` | Yes | Authorizes requests to Google Gemini |
| `GEMINI_MODEL` | No | Gemini model name; defaults to `gemini-3.5-flash-lite` |
| `REDIS_URL` | No | Redis connection URL; used for successful-result caching |
| `LANGFUSE_PUBLIC_KEY` | No | Enables Langfuse tracing |
| `LANGFUSE_SECRET_KEY` | No | Enables Langfuse tracing |

Example:

```env
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
REDIS_URL=
LANGFUSE_PUBLIC_KEY=
LANGFUSE_SECRET_KEY=
```

## Running the Application

### Command-line interface

```bash
python main.py
```

Enter the schema first and the question second.

### Gradio web interface

```bash
python gradio_app.py
```

Open the local URL shown in the terminal, usually `http://127.0.0.1:7860`.

## Schema Format

Use one table per line:

```text
users(id, name, age, city)
orders(id, user_id, amount, order_date)
employees(id, name, department, salary)
```

Only tables and columns written in this format are available to the validator. Relationships are not automatically inferred; joins require a relationship to be understandable from the supplied column names and context.

## Example Questions

```text
Show all users older than 25.
Show names and salaries of employees in the IT department.
Show users with age above 18 and city as Pune.
Show the total order amount for each user.
```

## How the Main Pipeline Works

1. **Input check:** Empty, oversized, or non-text input is rejected.
2. **Cache lookup:** Redis is checked for a matching successful response when configured.
3. **Routing and clarification:** Gemini checks whether the schema is sufficient and whether the question is clear. Ambiguous or unsupported questions return a helpful clarification instead of SQL.
4. **Generation preparation:** A clear, supported request proceeds to generation.
5. **SQL generation:** Gemini generates a structured SQL result.
6. **Basic SQL guardrails:** SQLGlot verifies syntax and allows only one read-only `SELECT` statement.
7. **Schema guardrails:** SQLGlot verifies that the SQL only uses supplied table and column names.
8. **Explanation:** A separate chain explains the final SQL in simple language.
9. **Caching:** Successful, validated SQL is stored in Redis for one hour.

## Safety and Validation

The project does not execute database commands. It has several additional safety rules:

- Only `SELECT` expressions are accepted.
- SQL with multiple statements is rejected.
- `DROP`, `CREATE`, `ALTER`, `INSERT`, `UPDATE`, `DELETE`, and `INTO` operations are rejected.
- Unknown tables and columns are rejected.
- Missing or ambiguous information must trigger clarification.
- User text is not allowed to change the system's safety rules.

Redis and Langfuse are optional. If either service is unavailable or not configured, the application continues to work.

## Testing

Offline guardrail tests can be run with:

```bash
python -m pytest -q
```

Run a specific automated test module:

```bash
python -m pytest tests/test_validation.py
```

Gemini-based manual tests require `GOOGLE_API_KEY`:

```bash
python -m tests.test_gemini
python -m tests.test_routing
python -m tests.test_complete_generation
```

Redis test:

```bash
python -m tests.test_redis_cache
```

## Evaluation

The `evaluation` folder contains tools for checking the project:

- `evaluate.py`: Runs the sample dataset and creates `evaluation_results.json`.
- `consistency_test.py`: Repeatedly generates SQL for the same question.
- `check_token_usage.py`: Checks the Gemini response and usage metadata.
- `test_redis_cache.py`: Tests Redis connectivity.

Run evaluation after configuring the Gemini API key:

```bash
python -m evaluation.evaluate
```

## Current Limitations

- The schema parser supports the simple `table(column, column)` format.
- The application does not inspect a live database.
- It does not execute SQL or return database records.
- SQL quality depends on the supplied schema and Gemini model.
- Redis cache entries expire after one hour.
- Ambiguous business terms may require clarification.

## Evaluation limits

The sample evaluation checks behavior, SQL/schema validation, reported tables and explanation keywords. It does not compare query semantics against expected SQL or execute queries. The included report is a saved example.
