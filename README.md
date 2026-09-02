# 🫀 Heart Disease Prediction using Machine Learning

A machine learning web application that predicts the likelihood of heart disease based on clinical parameters. Built with Python and deployed using Streamlit.

---

## 🔗 Live Demo

👉 [Click here to try the app](#) <!-- Replace with your Streamlit app link -->

---

## 📌 Problem Statement

Heart disease is one of the leading causes of death worldwide. Early detection can significantly improve patient outcomes. This project uses supervised machine learning to predict whether a patient is likely to have heart disease based on clinical data.

---

## 📊 Dataset

- **Source:** [UCI Heart Disease Dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)
- **Rows:** 303 patients
- **Target:** `1` = Heart Disease Present, `0` = No Heart Disease

### Features Used

| Feature | Description |
|---|---|
| age | Age of the patient |
| sex | Sex (1 = Male, 0 = Female) |
| cp | Chest pain type (0–3) |
| trestbps | Resting blood pressure |
| chol | Serum cholesterol (mg/dl) |
| fbs | Fasting blood sugar > 120 mg/dl |
| restecg | Resting ECG results |
| thalach | Maximum heart rate achieved |
| exang | Exercise induced angina |
| oldpeak | ST depression induced by exercise |
| slope | Slope of the peak exercise ST segment |
| ca | Number of major vessels colored by fluoroscopy |
| thal | Thalassemia type |

---

## ⚙️ Models Compared

| Model | Accuracy |
|---|---|
| Logistic Regression | ~88% |
| K-Nearest Neighbors | ~75% |
| Random Forest Classifier | ~92–93% ✅ |

> ✅ **Random Forest Classifier** was selected as the final model based on highest accuracy and evaluation metrics.

---

## 📈 Evaluation Metrics

- **Accuracy:** ~92–93%
- **Precision, Recall, F1-Score** via Classification Report
- **Confusion Matrix**
- **ROC-AUC Curve**

---

## 🛠️ Tech Stack

- **Language:** Python
- **Libraries:** scikit-learn, pandas, numpy, matplotlib, seaborn
- **Web App:** Streamlit
- **Model Saving:** Pickle
- **Deployment:** Streamlit Community Cloud

---

## 📁 Project Structure

```
heart-disease-app/
│
├── app.py                          # Streamlit web application
├── heart_disease_classification.pkl  # Saved ML model
├── heart-disease.csv               # Dataset
├── requirements.txt                # Dependencies
└── README.md                       # Project documentation
```

---

## 🚀 Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/heart-disease-app.git
   cd heart-disease-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

---

## 🧠 What I Learned

- End-to-end ML project workflow (EDA → Modelling → Evaluation → Deployment)
- Comparing multiple classification algorithms
- Hyperparameter tuning using GridSearchCV and RandomizedSearchCV
- Evaluating models beyond accuracy (Precision, Recall, ROC-AUC)
- Deploying ML models using Streamlit

---

## 👤 Author

**Your Name**
- LinkedIn: [linkedin.com/in/your-profile](#)
- GitHub: [github.com/your-username](#)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
