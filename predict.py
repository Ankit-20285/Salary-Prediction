import pickle
import pandas as pd

model = pickle.load(open("models/salary_prediction_model.pkl", "rb"))


new_employee = pd.DataFrame({
    "Age": [30],
    "Gender": ["Male"],
    "Education": ["Master"],
    "Department": ["IT"],
    "Experience": [6],
    "PerformanceScore": [9],
    "ProjectsCompleted": [8],
    "OvertimeHours": [12],
    "City": ["Hyderabad"]
})

prediction = model.predict(new_employee).round(2)

print(prediction)