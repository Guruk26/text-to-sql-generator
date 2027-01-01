"""Define automated pytest cases for input, SQL syntax and schema guardrails."""

import pytest

from src.guardrails.input_guardrails import validate_user_input
from src.guardrails.sql_guardrails import apply_sql_guardrails


SCHEMA = "users(id, name, age) orders(id, user_id, amount)"


@pytest.mark.parametrize("query", [
    "SELECT * FROM users WHERE age > 25",
    "SELECT u.name FROM users AS u",
    "SELECT u.name, o.amount FROM users u JOIN orders o ON u.id = o.user_id",
    "WITH x AS (SELECT name FROM users) SELECT x.name FROM x",
])
def test_valid_queries(query):
    assert apply_sql_guardrails(query, SCHEMA)[0]


@pytest.mark.parametrize("query", [
    "",
    "SELECT FROM users",
    "SELECT email FROM users",
    "SELECT * FROM customers",
    "SELECT o.name FROM orders o",
    "DELETE FROM users",
    "SELECT * INTO new_table FROM users",
    "SELECT * FROM users; DROP TABLE users",
])
def test_rejected_queries(query):
    assert not apply_sql_guardrails(query, SCHEMA)[0]


def test_input_validation():
    assert validate_user_input(SCHEMA, "Show users")[0]
    assert not validate_user_input("", "Show users")[0]
    assert not validate_user_input(SCHEMA, " ")[0]
    assert not validate_user_input(None, "Show users")[0]
