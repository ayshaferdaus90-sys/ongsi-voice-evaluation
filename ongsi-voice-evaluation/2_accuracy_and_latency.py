# Step 2: how accurate and how fast is each model?
# "Passed" = True when the model's JSON had all the expected fields right.

import pandas as pd
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

first_run = pd.read_csv("data/results_run1_both_models.csv", encoding="utf-8-sig")
final_qwen = pd.read_csv("data/results_final_qwen.csv", encoding="utf-8-sig")

# the final Qwen run is a separate (second) run after the prompts were improved
first_run["Run"] = "first run"
final_qwen["Run"] = "final run"
all_runs = pd.concat([first_run, final_qwen])

rows = []
for (run, model), part in all_runs.groupby(["Run", "Model"]):
    # accuracy_score compares "what we expected" (always True) with "what happened"
    expected = [True] * len(part)
    accuracy = accuracy_score(expected, part["Passed"])

    rows.append({
        "run": run,
        "model": model.replace("@cf/", ""),
        "phrases": len(part),
        "passed": int(part["Passed"].sum()),
        "accuracy_%": round(accuracy * 100, 1),
        "median_ms": int(part["LatencyMs"].median()),
        "p95_ms": int(part["LatencyMs"].quantile(0.95)),
    })

summary = pd.DataFrame(rows)
print(summary.to_string(index=False))

summary.to_csv("outputs/summary.csv", index=False)

# simple bar chart of accuracy
labels = summary["model"] + "\n(" + summary["run"] + ")"
plt.figure(figsize=(7, 4))
plt.bar(labels, summary["accuracy_%"])
plt.ylabel("Accuracy (%)")
plt.title("Voice extraction accuracy on 56 phrases")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("outputs/accuracy.png")
print("\nsaved outputs/summary.csv and outputs/accuracy.png")
