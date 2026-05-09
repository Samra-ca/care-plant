# Smart Plant Care System using Agentic AI

This is an end-to-end web application that uses AI/ML to analyze plant sensor data and provide intelligent watering recommendations. The system is agentic — capable of making autonomous decisions and planning future actions based on simulated weather and plant conditions.

## Tech Stack
- **Frontend**: React (Vite) + Vanilla CSS (Premium Glassmorphism Design)
- **Backend**: FastAPI + scikit-learn + SQLAlchemy
- **Database**: SQLite
- **Machine Learning**: Random Forest Classifier

## Setup Instructions

### 1. Backend Setup
1. Navigate to the `backend` directory.
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```

### 2. Frontend Setup
1. Navigate to the `frontend` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

## API Endpoints
- `POST /api/analyze`: Process sensor data and return AI predictions and actionable plans.
- `POST /api/schedule`: Generate a 7-day future watering schedule.
- `GET /api/history`: Fetch past sensor readings.
- `POST /api/feedback`: Submit user feedback to simulate self-improving behavior.
