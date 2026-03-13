# 📊 Bondora Credit Risk Prediction

An end-to-end Machine Learning project to predict loan default risk using the Bondora P2P lending dataset.

---

## 🚀 Project Overview

Credit risk prediction is an important problem in the financial industry. Lending platforms must identify borrowers who are likely to default in order to minimize financial losses.

This project builds a complete **machine learning pipeline** to predict whether a borrower will default on a loan using historical lending data from Bondora.

The pipeline includes:

- Data cleaning
- Feature engineering
- Handling missing values
- Outlier treatment
- Feature selection
- Class imbalance handling
- Model training and evaluation

---

## 📂 Dataset

Dataset used: [**Bondora P2P Lending Dataset**](https://drive.google.com/drive/folders/1lVgP2fo7ZmdqeA2h__NFuyIPZ6dZ75Gp?usp=drive_link)

Dataset details:

- Total Records: **134,529**
- Total Features: **112**

Target Variable:

| Value | Meaning |
|------|--------|
| 0 | Non-Default |
| 1 | Default / Late Payment |

---

## 🧠 Machine Learning Pipeline

### 1. Data Cleaning

- Removed duplicate rows
- Dropped columns with more than **40% missing values**
- Removed data leakage columns:
  - ExpectedLoss
  - ProbabilityOfDefault
  - DefaultDate

---

### 2. Feature Engineering

- Created target variable from loan **Status**
- Handled missing values
- Treated outliers using **IQR method**
- Encoded categorical variables using **One Hot Encoding**

---

### 3. Feature Selection

Used multiple techniques:

- Mutual Information
- Variance Threshold
- Variance Inflation Factor (VIF)

to reduce multicollinearity and improve model performance.

---

### 4. Handling Class Imbalance

The dataset contained imbalanced classes.

Applied:

SMOTE (Synthetic Minority Oversampling Technique)

to balance the dataset.

---

### 5. Feature Scaling

Numerical features were scaled using:

StandardScaler

---

## 🤖 Models Used

The following machine learning models were trained and evaluated:

- Logistic Regression
- Random Forest
- XGBoost

---

## 📈 Model Performance

| Model | Accuracy |
|------|---------|
| Logistic Regression | ~65% |
| Random Forest | ~75% |
| XGBoost | ~82% |

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

---

## 📊 Key Insights

- Credit score and loan characteristics are strong indicators of default risk.
- Handling class imbalance significantly improved model performance.
- Tree-based models performed better than linear models.

---

## 🛠 Tech Stack

**Programming Language**

Python

**Libraries**

- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn

**Tools**

- Jupyter Notebook
- Git
- GitHub

---

## 📁 Project Structure

```
bondora-credit-risk-prediction
│
├── data
│   └── bondora_dataset.csv
│
├── notebooks
│   └── credit_risk_model.ipynb
│
├── models
│   └── trained_model.pkl
│
├── src
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│
├── requirements.txt
└── README.md
```

---





---

⭐ If you like this project, please give it a **star on GitHub**.l risk management
