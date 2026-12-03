# Ongsi voice extraction: model evaluation

Small Python project from my part of **Ongsi**, a team project (business management app for small shops in Bangladesh, Jul 2026 – present).

Shop owners can speak a sentence in Bangla, for example *"I sold 2 t-shirts, 650 Taka each"*. A language model turns it into JSON that fills the form. My part was to check how good two models are at this and where they fail.

## What I did

1. Took the 56 example voice phrases that the app shows on its screens (sales, purchases, orders, expenses ...).
2. Sent each phrase to two models on Cloudflare Workers AI:
   - `Llama 3.1 8B`
   - `Qwen3 30B A3B`
3. Compared the JSON answer with the expected JSON (`Passed` = True/False).
4. Looked at accuracy, speed and the mistakes (this repo).

## Results

| Run | Model | Passed | Accuracy | Median time |
|---|---|---|---|---|
| first run | Llama 3.1 8B | 36 / 56 | 64.3% | 674 ms |
| first run | Qwen3 30B | 51 / 56 | 91.1% | 2641 ms |
| final run (after prompt fixes) | Qwen3 30B | 55 / 56 | 98.2% | 752 ms |

(The slow first Qwen run was probably a cold start, the final run was faster.)

![accuracy chart](outputs/accuracy.png)

What I found:
- Llama often changed Bangla names to English letters, left out fields or got numbers wrong.
- Qwen was much better, but it still made mistakes, for example it changed the name "আনিকা" to "আনিক".
- When I sent the **same** order phrase 5 times, Qwen passed only **3 of 5** times. So the model is not fully stable, even with temperature 0.

My recommendation: use the model only to make a draft. The user confirms it, and clear fields (phone, amount, quantity) are checked with normal code.

## Files

| File | What it does |
|---|---|
| `1_load_data.py` | loads the results and shows what is inside |
| `2_accuracy_and_latency.py` | accuracy (scikit-learn) and speed per model, saves a chart |
| `3_error_analysis.py` | which screens and fields fail most |
| `4_stability_check.py` | same phrase 5 times, is the answer the same? |
| `5_try_one_phrase.py` | sends one phrase to the API (needs your own Cloudflare keys) |

## How to run

```
pip install -r requirements.txt
python 1_load_data.py
python 2_accuracy_and_latency.py
python 3_error_analysis.py
python 4_stability_check.py
```

The scripts 1–4 read these files from the `data/` folder:

```
data/results_run1_both_models.csv
data/results_final_qwen.csv
data/stability/run1.csv ... run5.csv
```

Script 2 writes its table and chart into the `outputs/` folder (the files are already included).

## Limits (what this does not show)

- Only 56 phrases, so the numbers can change a lot with a few more cases.
- I improved the prompts on the same 56 phrases that I used for the final test, so 98.2% is probably too optimistic for new phrases.
- The checker (`Passed`) was written for this app, other rules could give slightly different numbers.
- I did not train a model. Scikit-learn is only used here for the accuracy metric.
