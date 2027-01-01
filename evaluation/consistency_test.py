
"""Repeatedly generate SQL for one question and report output consistency."""

from src.chains.main_chain import run_text_to_sql


schema = "users(id, name, age, city)"

question = "Show all users older than 25."

runs = 3
results = []

print("\n========== CONSISTENCY TEST ==========\n")

for i in range(runs):

    response = run_text_to_sql(schema, question)

    sql = response.sql_query.strip()

    results.append(sql)

    print(f"Run {i + 1}:")
    print(sql)
    print("-" * 40)


unique_results = set(results)

print("Total runs:", runs)
print("Unique SQL outputs:", len(unique_results))

if len(unique_results) == 1:
    print("Result: Consistent SQL output")
else:
    print("Result: Different SQL outputs detected.")
    print("Review whether the outputs are logically equivalent.")
