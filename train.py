import pandas as pd 
import pickle
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/Employee_Salary_Prediction_Dataset.csv")

X = df.drop("Salary", axis=1)
y = df["Salary"]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(drop="first"),
            ["Gender", "Department", "City"]
        ),
        (
            "ord",
            OrdinalEncoder(categories=[
                ["High School", "Diploma", "Bachelor", "Master", "PhD"]
            ]),
            ["Education"]
        )
    ],
    remainder="passthrough"
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

results = []

model = LinearRegression()


pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])
pipeline.fit(X_train, y_train)

with open("models/salary_prediction_model.pkl", "wb") as file: 
    pickle.dump(pipeline, file)