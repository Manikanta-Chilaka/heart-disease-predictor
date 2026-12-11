# Heart Disease Predictor

Predicts the likelihood of heart disease from 13 clinical measurements, using a tuned logistic regression model. A small Streamlit app (`app.py`) takes a patient's values and returns a prediction.

## Results

Trained on the UCI heart disease dataset (303 patients, 13 features) with an 80/20 train/test split (`np.random.seed(42)`: 242 train, 61 test).

| Model | Test accuracy |
|---|---|
| **Logistic regression (tuned, selected)** | **88.5%** |
| Random forest (600 trees) | 85.2% |
| K-nearest neighbours | 68.9% |

Selected model, on the 61-patient held-out test set:

| Metric | Score |
|---|---|
| Accuracy | 0.885 |
| Precision | 0.879 |
| Recall | 0.906 |
| F1 | 0.892 |
| ROC-AUC | 0.928 |

5-fold cross-validation on the full dataset: accuracy 0.845, precision 0.821, recall 0.921, F1 0.867, ROC-AUC 0.903.

Both logistic regression and random forest were tuned (GridSearchCV and RandomizedSearchCV respectively). The tuned logistic regression (C = 0.191, liblinear solver, max_iter 2000) held up better on the test set, so it is the model saved in `heart_disease_classification.pkl` and served by the app.

## Dataset

- Source: UCI Heart Disease dataset (Kaggle: `johnsmith88/heart-disease-dataset`)
- 303 rows, 13 features
- Target: `1` = heart disease present, `0` = absent
- Features: age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal

## Files

| File | What it is |
|---|---|
| `heart_disease_classification.ipynb` | EDA, model comparison, tuning and evaluation |
| `heart_disease_classification.pkl` | Final model, loaded by the app |
| `app.py` | Streamlit app: inputs for the 13 features, prediction |
| `heart-disease.csv` | Dataset |
| `heatmap.png` | Feature correlation heatmap from the notebook |

## Run the app

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Notes

- With 303 patients the test set is 61 patients, so one split is noisy; the 5-fold cross-validated numbers above are the more stable estimate.
- This is a teaching dataset, not clinical data. Not for medical use.

## Author

Manikanta Chilaka — [github.com/Manikanta-Chilaka](https://github.com/Manikanta-Chilaka) · [linkedin.com/in/manikantachilaka](https://www.linkedin.com/in/manikantachilaka/)
