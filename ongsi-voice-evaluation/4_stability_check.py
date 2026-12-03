# Step 4: does the model give the same answer every time?
# I sent the same order phrase (ADMIN-01) 5 times to Qwen, temperature 0.

import pandas as pd

runs = []
for i in range(1, 6):
    part = pd.read_csv(f"data/stability/run{i}.csv", encoding="utf-8-sig")
    part["run"] = i
    runs.append(part)

df = pd.concat(runs)

print(df[["run", "Id", "Passed", "LatencyMs", "Errors"]].to_string(index=False))
print()
print(f"Passed {int(df['Passed'].sum())} of {len(df)} runs")
print("Same phrase, same settings, but not always the same result.")
print()
print("What I would do about it:")
print("- keep the confirmation screen, so the user checks the draft")
print("- check clear fields (phone, amount) with normal code, not only the model")
print("- reject answers where a required field is missing")
