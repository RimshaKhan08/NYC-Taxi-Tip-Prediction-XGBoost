# 🚕 NYC Taxi Tip Prediction | XGBoost

##  Overview

This project predicts **taxi tip amounts** using the NYC Yellow Taxi dataset.
It demonstrates a complete **end-to-end machine learning pipeline** on a large real-world dataset, from preprocessing to model training, tuning, and evaluation.

---

## Objective

* Predict `tip_amount` using trip and time-based features
* Apply feature engineering on datetime fields
* Train and tune an **XGBoost Regressor**
* Evaluate model performance using RMSE
* Save the trained model for reuse

---

## Dataset

* NYC Yellow Taxi trip data
* ~4.5 million records
* Converted from `.txt` to `.csv`

**Target:** `tip_amount`

---

##  Key Features Engineered

* Pickup hour, day, and month
* Trip duration (minutes)
* Passenger count
* Trip distance
* Fare and extra charges
* Pickup & dropoff locations
* Payment type

---

##  Data Preprocessing

* Handled missing values (median & mode)
* Removed irrelevant columns and data leakage
* Filtered unrealistic values (distance, duration, fare, passengers)
* Ensured clean numeric data before training

---

##  Model

* **Algorithm:** XGBoost Regressor
* **Objective:** `reg:squarederror`
* **Hyperparameter tuning:** RandomizedSearchCV

**Best Parameters:**

```
n_estimators: 500
max_depth: 6
learning_rate: 0.1
subsample: 1
colsample_bytree: 0.8
```

---

##  Results

* **MSE:** 5.03
* **RMSE:** 2.24

The model predicts taxi tips with an average error of approximately **$2.24**.

---

##  Model Saving

* Trained model saved as:

```
xgb_tip_model.pkl
```

---

##  Tech Stack

* Python
* Pandas / cuDF
* XGBoost
* Scikit-learn
* Jupyter Notebook
* Joblib

---



* 🔹 Make this **ATS-optimized**
* 🔹 Add **resume bullet points** for this project
* 🔹 Write a **LinkedIn post** for it
* 🔹 Help you **deploy** it

Just say the word 💻✨
