from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import pickle
import numpy as np

app = FastAPI()

with open("student_performance_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html") as f:
        return f.read()

@app.post("/predict", response_class=HTMLResponse)
def predict(study_hours: float = Form(...), attendance: float = Form(...), previous_score: float = Form(...)):
    data = np.array([[study_hours, attendance, previous_score]])
    prediction = model.predict(data)[0]
    return f"""
    <h2>Hasil Prediksi</h2>
    <p>Prediksi Nilai Akhir: <b>{prediction:.2f}</b></p>
    <a href="/">Kembali</a>
    """
