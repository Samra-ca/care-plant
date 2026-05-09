import os
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

MODEL_PATH = "trained_model.joblib"

class PlantPredictor:
    def __init__(self):
        self.model = None
        self._load_or_train()

    def _load_or_train(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            self._train_model()

    def _train_model(self):
        data_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'sample_data.csv')
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Dataset not found at {data_path}")
            
        df = pd.read_csv(data_path)
        
        # Features should match exactly what predict() uses
        X = df[['soil_moisture', 'temperature', 'humidity', 'last_watered_hours']]
        y = df['status']
        
        self.model = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42)
        self.model.fit(X, y)
        
        # Save model
        joblib.dump(self.model, MODEL_PATH)

    def predict(self, soil_moisture: float, temperature: float, humidity: float, last_watered_hours: float):
        features = [[soil_moisture, temperature, humidity, last_watered_hours]]
        prediction = self.model.predict(features)[0]
        
        # Get confidence score
        probabilities = self.model.predict_proba(features)[0]
        confidence = float(np.max(probabilities))
        
        return {
            "status": prediction,
            "confidence_score": confidence
        }

predictor = PlantPredictor()
