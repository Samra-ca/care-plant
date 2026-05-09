def evaluate_action(ml_status: str, confidence: float, soil_moisture: float) -> dict:
    """
    Combines ML prediction with business rules.
    """
    reasoning = []
    action = "NO_ACTION"
    
    # Rule 1: Critical moisture override
    if soil_moisture < 15:
        action = "WATER_NOW"
        reasoning.append("CRITICAL: Soil moisture below 15%.")
    elif soil_moisture > 75:
        action = "DO_NOT_WATER"
        reasoning.append("CRITICAL: Soil moisture above 75%. Risk of root rot.")
    else:
        # Rely on ML if not in critical thresholds
        if ml_status == "needs_water":
            if confidence > 0.8:
                action = "WATER_SOON"
                reasoning.append(f"AI suggests watering with high confidence ({confidence:.2f}).")
            else:
                action = "MONITOR"
                reasoning.append("AI suggests watering, but confidence is low. Monitor closely.")
        elif ml_status == "healthy":
            action = "NO_ACTION"
            reasoning.append("Plant is currently healthy.")
        elif ml_status == "overwatered":
            action = "DO_NOT_WATER"
            reasoning.append("AI detects overwatering. Stop watering immediately.")
            
    return {
        "action": action,
        "reasoning": " ".join(reasoning)
    }
