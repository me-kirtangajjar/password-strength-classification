# Password Strength Classification using Machine Learning

## Project Overview
This project implements a machine learning-based system to classify passwords into
Weak, Medium, and Strong categories. The goal is to improve cybersecurity awareness
by providing real-time password strength evaluation and suggestions.

This project was developed as part of the MCA Minor Project (21CSA697A) at
Amrita University.

---

## Technologies Used
- Python 3
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- GitHub

---

## Dataset
A small anonymized and synthetic password dataset is used.
Password strength labels:
- 0 → Weak
- 1 → Medium
- 2 → Strong

No real user passwords are stored or processed.

---

## Features Extracted
- Password length
- Uppercase character count
- Lowercase character count
- Digit count
- Special character count
- Entropy (randomness)

---

## Machine Learning Model
- Random Forest Classifier
- Trained on extracted numerical features
- Model saved using joblib

---

## How to Run the Project

### 1. Install required libraries
```bash
pip install pandas numpy scikit-learn streamlit joblib
```

### 2. Train the model
```bash
python train_model.py
```

### 3. Run the application
```bash
streamlit run app.py
```