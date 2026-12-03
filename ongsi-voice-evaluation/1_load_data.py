# Step 1: look at the data
# Each row = one Bangla voice phrase sent to one language model.

import pandas as pd

# results of the first full run (both models, 56 phrases each)
df = pd.read_csv("data/results_run1_both_models.csv", encoding="utf-8-sig")

print("rows and columns:", df.shape)
print()
print("columns:", list(df.columns))
print()

# how many phrases per model?
print(df["Model"].value_counts())
print()

# how many phrases per screen of the app?
print(df["Screen"].value_counts())
print()

# first 3 rows (only a few columns, easier to read)
print(df[["Model", "Id", "Passed", "LatencyMs"]].head(3))
