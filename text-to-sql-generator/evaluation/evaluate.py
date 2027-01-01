
"""Run the evaluation dataset and create a pass/fail JSON report."""

import json
from pathlib import Path

from src.chains.main_chain import run_text_to_sql
from src.validators.sql_validator import validate_sql
from src.validators.schema_validator import validate_schema


# Load evaluation dataset
dataset_path = Path(__file__).with_name("evaluation_dataset.json")

with open(dataset_path, "r", encoding="utf-8") as file:
    test_cases = json.load(file)


results = []

print("\n========== ADVANCED LLM EVALUATION ==========\n")


for test in test_cases:

    print(f"Running Test {test['id']}...")

    response = run_text_to_sql(
        test["schema"],
        test["question"]
    )

    generated_sql = response.sql_query.strip()
    explanation = response.explanation.strip()

    # 1. Behaviour evaluation
    if test["expected_behavior"] == "sql":
        behavior_pass = bool(generated_sql)
    else:
        behavior_pass = not generated_sql

    # 2. SQL validation
    if generated_sql:
        sql_pass, sql_message = validate_sql(generated_sql)

        schema_pass, schema_message = validate_schema(
            generated_sql,
            test["schema"]
        )
    else:
        sql_pass = test["expected_behavior"] == "clarification"
        schema_pass = sql_pass
        sql_message = "No SQL generated"
        schema_message = "No SQL generated"

    # 3. Explanation keyword evaluation
    explanation_lower = explanation.lower()

    keywords = test["expected_keywords"]

    matched_keywords = [
        word for word in keywords
        if word.lower() in explanation_lower
    ]

    explanation_score = (
        len(matched_keywords) / len(keywords) * 100
        if keywords else 100
    )

    explanation_pass = explanation_score >= 50

    # 4. Expected table evaluation
    tables_pass = all(
        table.lower() in [
            name.lower() for name in response.tables_used
        ]
        for table in test["expected_tables"]
    )

    # Overall result
    passed = (
        behavior_pass
        and sql_pass
        and schema_pass
        and tables_pass
        and explanation_pass
    )

    result = {
        "test_id": test["id"],
        "passed": passed,
        "behavior_pass": behavior_pass,
        "sql_valid": sql_pass,
        "schema_compliant": schema_pass,
        "tables_correct": tables_pass,
        "explanation_score": round(explanation_score, 2),
        "generated_sql": generated_sql,
        "explanation": explanation,
        "sql_validation_message": str(sql_message),
        "schema_validation_message": str(schema_message)
    }

    results.append(result)

    print("Overall:", "PASS" if passed else "FAIL")
    print("Explanation score:", round(explanation_score, 2), "%")
    print("-" * 50)


# Calculate metrics
total = len(results)

passed = sum(
    1 for result in results if result["passed"]
)

accuracy = passed / total * 100 if total else 0

avg_explanation = (
    sum(r["explanation_score"] for r in results) / total
    if total else 0
)

print("\n========== EVALUATION REPORT ==========")

print("Total tests:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print(f"Overall pass rate: {accuracy:.2f}%")
print(f"Average explanation keyword score: {avg_explanation:.2f}%")


# Save report
report_path = Path(__file__).with_name("evaluation_results.json")

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nEvaluation report saved:", report_path)
