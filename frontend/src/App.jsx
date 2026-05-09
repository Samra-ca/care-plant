import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Sprout, Droplets, Thermometer, Wind, Calendar, RefreshCw, Sliders } from 'lucide-react';

const API_URL = 'http://localhost:8000/api';

function App() {
  const [sensorData, setSensorData] = useState({
    soil_moisture: 45.2,
    temperature: 24.5,
    humidity: 55.0,
    last_watered_hours: 12.5
  });
  
  const [analysis, setAnalysis] = useState(null);
  const [schedule, setSchedule] = useState([]);
  const [loading, setLoading] = useState(false);

  // Analyze the current sensorData
  const fetchAnalysis = async (dataToAnalyze = sensorData) => {
    setLoading(true);
    try {
      const res = await axios.post(`${API_URL}/analyze`, dataToAnalyze);
      setAnalysis(res.data);
      
      const schedRes = await axios.post(`${API_URL}/schedule`, {
        plant_type: 'Monstera',
        current_moisture: dataToAnalyze.soil_moisture
      });
      setSchedule(schedRes.data.schedule);
    } catch (error) {
      console.error("Error fetching analysis:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    // Initial fetch on load
    fetchAnalysis();
  }, []);

  // Handle manual form input change
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setSensorData({
      ...sensorData,
      [name]: parseFloat(value) || 0
    });
  };

  const handleManualSubmit = (e) => {
    e.preventDefault();
    fetchAnalysis(sensorData);
  };

  const getStatusBadge = (status) => {
    if (!status) return null;
    if (status === 'healthy') return <span className="status-badge badge-healthy">Healthy</span>;
    if (status === 'needs_water') return <span className="status-badge badge-warning">Needs Water</span>;
    return <span className="status-badge badge-danger">Overwatered</span>;
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="app-title">
          <Sprout size={32} />
          CarePlant AI
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--text-secondary)' }}>
          <div className="live-indicator"></div>
          Manual Input Mode
        </div>
      </header>

      <main className="main-container">
        {/* Left Column: Input Form & Stats */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '32px' }}>
          
          <section className="glass-panel">
            <h2 style={{ marginBottom: '24px', fontSize: '1.4rem', display: 'flex', alignItems: 'center', gap: '8px' }}>
              <Sliders size={24} color="var(--accent-primary)" />
              Provide Plant Details
            </h2>
            <form onSubmit={handleManualSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  <label style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Soil Moisture (%)</label>
                  <input 
                    type="number" 
                    step="0.1"
                    name="soil_moisture" 
                    value={sensorData.soil_moisture} 
                    onChange={handleInputChange}
                    style={{ padding: '12px', borderRadius: '8px', border: '1px solid var(--border-glass)', background: 'rgba(255,255,255,0.05)', color: 'white' }}
                  />
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  <label style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Temperature (°C)</label>
                  <input 
                    type="number" 
                    step="0.1"
                    name="temperature" 
                    value={sensorData.temperature} 
                    onChange={handleInputChange}
                    style={{ padding: '12px', borderRadius: '8px', border: '1px solid var(--border-glass)', background: 'rgba(255,255,255,0.05)', color: 'white' }}
                  />
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  <label style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Humidity (%)</label>
                  <input 
                    type="number" 
                    step="0.1"
                    name="humidity" 
                    value={sensorData.humidity} 
                    onChange={handleInputChange}
                    style={{ padding: '12px', borderRadius: '8px', border: '1px solid var(--border-glass)', background: 'rgba(255,255,255,0.05)', color: 'white' }}
                  />
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  <label style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Last Watered (Hours)</label>
                  <input 
                    type="number" 
                    step="0.1"
                    name="last_watered_hours" 
                    value={sensorData.last_watered_hours} 
                    onChange={handleInputChange}
                    style={{ padding: '12px', borderRadius: '8px', border: '1px solid var(--border-glass)', background: 'rgba(255,255,255,0.05)', color: 'white' }}
                  />
                </div>
              </div>
              <button type="submit" className="btn btn-primary" style={{ marginTop: '8px', justifyContent: 'center' }}>
                <RefreshCw size={18} />
                Analyze with AI Dataset
              </button>
            </form>
          </section>

          {/* AI Analysis Result */}
          <section className="glass-panel">
            <h2 style={{ marginBottom: '24px', fontSize: '1.4rem', display: 'flex', justifyContent: 'space-between' }}>
              AI Diagnosis
              {analysis && getStatusBadge(analysis.ml_prediction.status)}
            </h2>
            
            {loading && !analysis ? (
              <p>Analyzing plant data based on dataset...</p>
            ) : analysis ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
                <div style={{ padding: '16px', background: 'rgba(255,255,255,0.05)', borderRadius: '12px' }}>
                  <h3 style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginBottom: '8px', textTransform: 'uppercase' }}>Recommended Action</h3>
                  <p style={{ fontSize: '1.2rem', fontWeight: '500', color: analysis.action_plan.action === 'WATER_NOW' ? 'var(--accent-warning)' : analysis.action_plan.action === 'DO_NOT_WATER' ? 'var(--accent-danger)' : 'var(--text-primary)' }}>
                    {analysis.action_plan.action.replace(/_/g, ' ')}
                  </p>
                </div>
                <div style={{ padding: '16px', background: 'rgba(255,255,255,0.05)', borderRadius: '12px' }}>
                  <h3 style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginBottom: '8px', textTransform: 'uppercase' }}>Reasoning</h3>
                  <p style={{ lineHeight: '1.5' }}>{analysis.action_plan.reasoning}</p>
                </div>
              </div>
            ) : null}
          </section>

        </div>

        {/* Right Column */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '32px' }}>
          {/* Agentic Schedule */}
          <section className="glass-panel" style={{ height: '100%' }}>
            <h2 style={{ marginBottom: '24px', fontSize: '1.4rem', display: 'flex', alignItems: 'center', gap: '8px' }}>
              <Calendar size={24} color="var(--accent-primary)" />
              7-Day Prediction
            </h2>
            
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              {schedule.length > 0 ? schedule.map((day, idx) => (
                <div key={idx} className="schedule-item">
                  <div style={{ display: 'flex', flexDirection: 'column', gap: '4px' }}>
                    <span className="schedule-date">{new Date(day.date).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' })}</span>
                    <span style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>Temp: {day.predicted_temp}°C | Rain: {day.rain_prob * 100}%</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center' }}>
                    {day.action === 'water' ? (
                      <span className="schedule-action action-water" style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                        <Droplets size={16} /> {day.amount_ml}ml
                      </span>
                    ) : (
                      <span className="schedule-action action-none">No Action</span>
                    )}
                  </div>
                </div>
              )) : (
                <p style={{ color: 'var(--text-secondary)' }}>Loading schedule...</p>
              )}
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

export default App;
