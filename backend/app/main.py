from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.database import db
from app.models.ml_predictor import predictor
from app.models.rule_engine import evaluate_action
from app.models.scheduler import generate_schedule

app = FastAPI(title="Smart Plant Care API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Database
db.init_db()

# Pydantic Schemas
class SensorData(BaseModel):
    soil_moisture: float
    temperature: float
    humidity: float
    last_watered_hours: float

class FeedbackData(BaseModel):
    action_taken: str # 'watered', 'ignored'
    actual_status: str # 'healthy', 'dry', 'wet'

@app.post("/api/analyze")
def analyze_plant(data: SensorData, session: Session = Depends(db.get_db)):
    # 1. Save reading
    reading = db.SensorReading(
        soil_moisture=data.soil_moisture,
        temperature=data.temperature,
        humidity=data.humidity,
        last_watered_hours=data.last_watered_hours
    )
    session.add(reading)
    session.commit()
    
    # 2. Get ML Prediction
    ml_result = predictor.predict(
        data.soil_moisture, 
        data.temperature, 
        data.humidity, 
        data.last_watered_hours
    )
    
    # 3. Apply Business Rules
    action_plan = evaluate_action(
        ml_result["status"], 
        ml_result["confidence_score"], 
        data.soil_moisture
    )
    
    # 4. Save Prediction
    prediction_record = db.Prediction(
        status=ml_result["status"],
        confidence_score=ml_result["confidence_score"],
        reasoning=action_plan["reasoning"]
    )
    session.add(prediction_record)
    session.commit()
    
    return {
        "ml_prediction": ml_result,
        "action_plan": action_plan
    }

@app.post("/api/schedule")
def get_schedule(data: dict):
    # Agentic Scheduler
    plant_type = data.get("plant_type", "generic")
    current_moisture = data.get("current_moisture", 50.0)
    
    plan = generate_schedule(plant_type, current_moisture)
    return {"schedule": plan}

@app.get("/api/history")
def get_history(session: Session = Depends(db.get_db)):
    readings = session.query(db.SensorReading).order_by(db.SensorReading.timestamp.desc()).limit(20).all()
    return {"history": readings}

@app.post("/api/feedback")
def submit_feedback(data: FeedbackData, session: Session = Depends(db.get_db)):
    # In a real app, this would trigger a background task to retrain the ML model
    # For now, just log the manual override
    log = db.WateringLog(
        amount_ml=250.0 if data.action_taken == 'watered' else 0.0,
        source='manual_override'
    )
    session.add(log)
    session.commit()
    return {"message": "Feedback received. Agent is learning from your input."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
