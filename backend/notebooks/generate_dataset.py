import pandas as pd
import numpy as np
import os

def generate_plant_data(n_samples=5000):
    np.random.seed(42)
    
    # Generate random features with some realistic correlations
    # Most plants do well between 20-30 C, 40-60% humidity, 30-60% moisture
    
    temperature = np.random.normal(25, 5, n_samples)
    humidity = np.random.normal(50, 15, n_samples)
    last_watered_hours = np.random.exponential(24, n_samples)
    
    # Soil moisture typically decreases as last_watered_hours increases and temperature increases
    soil_moisture_base = 80 - (last_watered_hours * 0.5) - ((temperature - 20) * 0.5)
    # Add some noise
    soil_moisture = soil_moisture_base + np.random.normal(0, 5, n_samples)
    
    # Clip values to realistic bounds
    temperature = np.clip(temperature, 10, 45)
    humidity = np.clip(humidity, 10, 95)
    soil_moisture = np.clip(soil_moisture, 5, 95)
    last_watered_hours = np.clip(last_watered_hours, 1, 120)
    
    labels = []
    for i in range(n_samples):
        temp = temperature[i]
        hum = humidity[i]
        moisture = soil_moisture[i]
        hours = last_watered_hours[i]
        
        # Complex conditional logic for status
        if moisture < 25:
            labels.append("needs_water")
        elif moisture > 70 and hours > 12:
            labels.append("overwatered")
        elif temp > 35 and moisture < 40:
            # Heat stress acts like needs water but accelerated
            labels.append("needs_water")
        elif moisture >= 25 and moisture <= 70:
            labels.append("healthy")
        else:
            labels.append("healthy") # default
            
    df = pd.DataFrame({
        'temperature': np.round(temperature, 1),
        'humidity': np.round(humidity, 1),
        'soil_moisture': np.round(soil_moisture, 1),
        'last_watered_hours': np.round(last_watered_hours, 1),
        'status': labels
    })
    
    # Ensure directory exists
    os.makedirs('../data', exist_ok=True)
    df.to_csv('../data/sample_data.csv', index=False)
    print(f"Generated {n_samples} samples and saved to ../data/sample_data.csv")
    
    print("\nClass distribution:")
    print(df['status'].value_counts())

if __name__ == "__main__":
    generate_plant_data()
