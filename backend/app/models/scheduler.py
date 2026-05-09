from datetime import datetime, timedelta
import random

def generate_schedule(plant_type: str, current_moisture: float):
    """
    Agentic algorithm to plan future watering.
    Considers mock weather forecast and current state.
    """
    schedule = []
    current_date = datetime.utcnow()
    
    # Mocking weather forecast
    forecast = [{"day": i, "temp": random.uniform(20, 35), "rain_prob": random.uniform(0, 1)} for i in range(1, 8)]
    
    simulated_moisture = current_moisture
    
    for day_data in forecast:
        current_date += timedelta(days=1)
        
        # Simulated moisture drop based on temperature
        drop_rate = 5 + (day_data["temp"] - 20) * 0.5
        simulated_moisture -= drop_rate
        
        action = "none"
        amount = 0
        
        # Decide if watering is needed
        if simulated_moisture < 30:
            if day_data["rain_prob"] > 0.7:
                # Agent decides to wait for rain
                pass
            else:
                action = "water"
                amount = 250 # ml
                simulated_moisture += 40 # simulated increase after watering
                
        schedule.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "predicted_temp": round(day_data["temp"], 1),
            "rain_prob": round(day_data["rain_prob"], 2),
            "simulated_moisture_before": round(simulated_moisture + drop_rate, 1),
            "action": action,
            "amount_ml": amount
        })
        
    return schedule
