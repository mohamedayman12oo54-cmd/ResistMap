# Ceftazidime susceptibility prediction from other antibiotic results

## What the AI does

For each bacterial isolate in the dataset, the model takes the reported **S / I / R** results (Susceptible, Intermediate, Resistant) for *other* antibiotics and predicts the **ceftazidime** category for that isolate.

It is a classification task with three classes: `S`, `I`, `R`. The model learns from isolates whose ceftazidime result is known and uses that to predict isolates where it is not used as an input.

Four models are compared:

| Model | Role |
|---|---|
| Majority baseline | Always predicts the most common class. Shows the effect of class imbalance. |
| Availability only | Logistic Regression that only sees *which* tests were reported, not their results. Checks whether the pattern of testing carries signal by itself. |
| Logistic Regression | Simple categorical classifier on the reported S/I/R results. |
| Balanced Logistic Regression | Same as above, but gives rare classes (especially `I`) more weight. |
| Random Forest | Tree ensemble that can model interactions between test results. |

## Notebooks

Run them in order:

1. **`01_Data_Analysis.ipynb`**: loads `other_ast_data.csv`, checks the cohort, and looks at class counts, study breakdown and how many antibiotic results each isolate has.
2. **`02_Model_Selection.ipynb`**: trains the models using leave-one-study-fold-out evaluation, writes `held_out_predictions.csv`, and refits Logistic Regression and Random Forest on the full data into `other_ast_models.joblib`.
3. **`03_Evaluation_Metrics.ipynb`**: scores the saved held-out predictions (accuracy, balanced accuracy, macro F1, per-class recall, confusion matrices) and writes `metrics.csv`.

## How the evaluation works

- There are four existing study folds (one pools the smaller studies). In each round the model trains on three folds and predicts the fourth.
- Study groups and isolate clusters stay together, so the same study never appears in both training and test data.
- Only antibiotics with at least **50 usable results** in the training folds are used as inputs.
- Missing results are encoded as their own category. Categories are one-hot encoded using training rows only.
- When none of the selected tests is available for an isolate, the model falls back to the training majority class.

## Results (pooled held-out predictions, from `metrics.csv`)

| Model | Accuracy | Balanced accuracy | Macro F1 | Recall I |
|---|---|---|---|---|
| Majority baseline | 0.869 | 0.333 | 0.310 | 0.000 |
| Availability only | 0.358 | 0.196 | 0.191 | 0.000 |
| Logistic Regression | 0.912 | 0.590 | 0.576 | 0.075 |
| Balanced Logistic Regression | 0.888 | 0.586 | 0.571 | 0.183 |
| Random Forest | 0.918 | 0.556 | 0.538 | 0.000 |

Random Forest has the highest raw accuracy but never predicts the `I` class correctly. Logistic Regression has the best balanced accuracy. Which one to use depends on how much the `I` class matters for the decision.

## Limitations

- The test panels differ between studies, and so do the test methods and interpretation standards. Results from one study may not transfer to another.
- The `I` class is small, so per-class estimates for `I` are unreliable.
- The four folds were also used during exploration. These results are exploratory, not from an independent external test set.
- The data does not record the order in which results became available, so the model cannot be used to show what would have been known at the time of testing.
- This is a research model. It is not validated for clinical decisions.

## Files

| File | Contents |
|---|---|
| `01_Data_Analysis.ipynb` | Data inspection and exploratory analysis |
| `02_Model_Selection.ipynb` | Model training and held-out prediction |
| `03_Evaluation_Metrics.ipynb` | Scoring and model comparison |
| `other_ast_data.csv` | Isolate-level dataset (one row per isolate, `ast__*` columns = other antibiotics, `target` = ceftazidime S/I/R) |
| `held_out_predictions.csv` | One held-out prediction per isolate per model |
| `metrics.csv` | Accuracy, balanced accuracy, macro F1 and per-class recall per model and fold |
| `other_ast_models.joblib` | Saved Logistic Regression and Random Forest models with their feature list |

## Running

Requires Python with `pandas`, `scikit-learn`, `matplotlib`, `joblib` and `threadpoolctl`.

The notebooks look for their data files in the folder they are run from. Keep the CSV and `.joblib` files in the same folder as the notebooks, or run them from the folder that contains the data.
