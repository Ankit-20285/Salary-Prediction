# 🏠 Salary Prediction

A Machine Learning project that predicts salary based on features like experience, department, performancescore, projectscompleted, and more.

---

## 🚀 Features

- Predict Salary using Machine Learning
- Data preprocessing with Scikit-Learn Pipeline
- One-Hot Encoding , Ordinal Encoding and for categorical features
- Compared multiple regression models
- Model evaluation using MAE, RMSE, and R² Score
- Save and load trained model using Pickle
- Streamlit web application for predictions

---

## 📂 Dataset

Dataset contains information about employee including:
- Age
- Gender
- Education
- Experience
- Department
- Performance Score
- Projects Completed
- OverTime Hours 
- City

Target:
- Salary

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit
- Pickle

---

## 📁 Project Structure

```
Salary-Prediction/
│
├── data/
│   └── Employee_Salary_Prediction_Dataset.csv
│
├── images/
│   └── home_page.png
│   └── model_comparison.png
│   └── prediction_result.png
│
│─── models/
│   └── salary_prediction_model.pkl
│
│─── notebooks/
│   └── EDA.ipynb
│
├── train.py
├── predict.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🤖 Models Compared

| Model | MAE | RMSE | R² |
|------|------:|------:|------:|
| Linear Regression | 4200.10 | 4977.93 | 0.96 |
| Random Forest | 6638.42 | 8218.68 | 0.88 |
| Decision Tree | 8653.60 | 10599.15 | 0.81 |
| KNN | 9811.67 | 11600.89 | 0.77 |

**Best Model:** Linear Regression

---

## 📈 Model Performance

- MAE: 4200.10
- RMSE: 4977.93
- R² Score: 0.96

---

## ▶️ How to Run

Clone the repository

```bash
git clone https://github.com/Ankit-20285/House-Price-Prediction.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Train the model

```bash
python train.py
```

Run prediction

```bash
python predict.py
```

Run the Streamlit app

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Model Comparison
![Model Comparison](images/model_comparison.png)

### Home Page 
![Home Page](images/home_page.png)

### Prediction
![Predicted Price](images/prediction_result.png)
---

## 🔮 Future Improvements

- Hyperparameter tuning
- Feature importance visualization
- Deploy on Streamlit Cloud
- Add more datasets
- Improve UI

---

## 👨‍💻 Author

**Ankit Singh**
