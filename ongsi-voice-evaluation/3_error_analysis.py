# Step 3: where do the models make mistakes?

import json
import pandas as pd
from sklearn.metrics import accuracy_score

df = pd.read_csv("data/results_run1_both_models.csv", encoding="utf-8-sig")


# --- part A: which screens fail most? ---
df["Failed"] = ~df["Passed"]
by_screen = df.groupby(["Model", "Screen"])["Failed"].sum().reset_index()
by_screen = by_screen[by_screen["Failed"] > 0]
print("Failed phrases per screen:")
print(by_screen.to_string(index=False))
print()


# --- part B: which fields are wrong? ---
def clean(value):
    # make values comparable: numbers as numbers, text without spaces
    if isinstance(value, bool) or value is None:
        return value
    try:
        return float(value)
    except (TypeError, ValueError):
        return str(value).strip()


field_rows = []
for _, row in df.iterrows():
    expected = json.loads(row["Expected"])
    answer = json.loads(row["Response"])
    for field, wanted in expected.items():
        got = answer.get(field)
        # a missing "false" counts as false
        if wanted is False and got is None:
            got = False
        field_rows.append({
            "model": row["Model"].replace("@cf/", ""),
            "field": field,
            "correct": clean(got) == clean(wanted),
        })

fields = pd.DataFrame(field_rows)

# accuracy per field name (only fields that were checked at least 3 times)
for model, part in fields.groupby("model"):
    print("Field accuracy for", model)
    result = []
    for field, p in part.groupby("field"):
        if len(p) >= 3:
            acc = accuracy_score([True] * len(p), p["correct"])
            result.append((field, len(p), round(acc * 100)))
    result.sort(key=lambda x: x[2])
    for field, n, acc in result[:5]:
        print(f"  {field:20} {acc}% (checked {n} times)")
    print()


# --- part C: the error messages of failed phrases ---
failed = df[df["Failed"]]
print("Some error messages from the checker:")
for _, row in failed.head(8).iterrows():
    print("-", row["Id"], "|", row["Model"].replace("@cf/", ""), "|", row["Errors"])
