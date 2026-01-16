import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = pd.read_csv("student_data.csv")

X = data[['study_hours', 'attendance', 'previous_score']]
y = data['final_score']

model = LinearRegression()
model.fit(X, y)

with open("student_performance_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully")
