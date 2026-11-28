import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
# pydantic use for Model Saving Data validation

app = FastAPI(
    title="MLOps Model Deployment API",
    description="FastAPI machine learning inference service deployed on te Render.",
    version="1.0.0",
)

# loading the  model
try:
    model = joblib.load("model.joblib")
    print("Loaded model.joblib successfully.")
except Exception as e:
    model = None
    print(f"Warning: model.joblib could not be loaded: {e}")

# Define input schema
class IrisInput(BaseModel):
    sepal_length: float = Field(..., description="Sepal Length (cm)", json_schema_extra={"example": 5.1})
    sepal_width: float = Field(..., description="Sepal Width (cm)", json_schema_extra={"example": 3.5})
    petal_length: float = Field(..., description="Petal Length (cm)", json_schema_extra={"example": 1.4})
    petal_width: float = Field(..., description="Petal Width (cm)", json_schema_extra={"example": 0.2})

target_names = ["setosa", "versicolor", "virginica"]

@app.get("/")
def home():
    return {
        "status": "healthy",
        "service": "MLOps FastAPI Service",
        "docs_url": "/docs"
    }

@app.post("/predict")
def predict(data: IrisInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Model is not loaded. Please ensure model.joblib is present.")
    
    features = np.array([[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]])
    
    prediction = int(model.predict(features)[0])
    prediction_label = target_names[prediction] if prediction < len(target_names) else str(prediction)
    
    return {
        "prediction_class": prediction,
        "prediction_label": prediction_label
    }
