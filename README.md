## Live Demo

[Open Text-to-SQL Generator](https://gururajkhule-text-to-sql-generator.hf.space)


---
title: Text-to-SQL Generator
emoji: 🧠
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.34.0
python_version: "3.12"
app_file: app.py
pinned: false
---

# AI-Powered Text-to-SQL Generator

Convert natural-language questions into SQL using Google Gemini, LangChain and SQLGlot. The application returns a query, an explanation, tables used and filtering conditions.

**[Live Demo](https://gururajkhule-text-to-sql-generator.hf.space)** · [Hugging Face Space](https://huggingface.co/spaces/GururajKhule/text-to-sql-generator)

## Problem Statement

Writing SQL requires knowledge of database schemas and query syntax. Users may also ask ambiguous questions or request nonexistent columns. This application helps users draft queries from plain English and identify requests that need clarification.

## Objectives

- Generate SQL from a supplied schema and natural-language question.
- Validate query structure and references to known tables and columns.
- Explain generated SQL and request clarification when information is missing.
- Provide web and command-line interfaces.

## Key Features

- Gradio web interface and command-line interface.
- Gemini-based request routing and structured SQL generation.
- SQLGlot syntax, read-only and schema checks.
- Clarification for ambiguous or unsupported questions.
- Optional Redis caching and Langfuse tracing.
- Automated validation tests and sample evaluation tools.

## Architecture and Workflow

![Project architecture](docs/project_flow_and_architecture.png)

1. Validate the schema and question.
2. Check the optional Redis cache.
3. Use Gemini to assess clarity and schema compatibility.
4. Generate SQL for supported requests.
5. Validate SQL and schema references with SQLGlot.
6. Explain the query, cache successful results and return the response.

The application generates SQL for review. It does not connect to a database or execute queries.

## Technologies

| Tool | Purpose |
|---|---|
| Python | Application logic |
| Google Gemini | Analysis and SQL generation |
| LangChain | Prompt and model workflows |
| SQLGlot | SQL parsing and validation |
| Pydantic | Structured responses |
| Gradio | Web interface |
| Redis | Optional caching |
| Langfuse | Optional tracing |
| pytest | Automated testing |

## Installation

Use Python 3.12 and a Gemini API key. Run these commands from the project root in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit the local .env file and set GOOGLE_API_KEY to your key. Set GEMINI_MODEL to a model available to your key. Redis and Langfuse settings can remain blank. Never commit credentials or .env.

## Run Locally

```powershell
.\.venv\Scripts\python.exe gradio_app.py
```

Open the localhost URL printed in the terminal. Enter both fields and click Generate SQL.

Example schema

```text
users(id, name, age, city)
```

Example question

```text
Show all users older than 25.
```

Example output

```sql
SELECT id, name, age, city FROM users WHERE age > 25;
```

For the command-line interface

```powershell
.\.venv\Scripts\python.exe main.py
```

## Testing

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The sample evaluation makes live Gemini requests and may consume API quota.

```powershell
.\.venv\Scripts\python.exe -m evaluation.evaluate
```

## Implementation Details

The main workflow lives in src/chains/main_chain.py and src/chains/routing_chain.py. Separate chains generate SQL and explanations. Input validation is in src/guardrails and SQL checks are in src/validators. Schemas use the format table(column, column), with one table per line.

## Project Structure

```text
app.py                 Hosted Gradio entry point
gradio_app.py          Web interface
main.py                Command-line interface
config.py              Environment configuration
src/chains/            Routing, generation and explanation
src/guardrails/        Input and SQL checks
src/validators/        SQL and schema validation
src/prompts/           Prompts and response models
src/cache/             Redis integration
src/observability/     Langfuse integration
tests/                 Automated and manual checks
evaluation/            Evaluation dataset and tools
docs/                  Architecture diagram
```

## Limitations

Generated SQL requires review. Validation cannot guarantee that a query answers the intended question. Complex schemas and database-specific dialects may need additional handling. Gemini requires internet access and available API quota.
