# Y654 Virtual Gaming Platform & Y654 AI

An educational virtual gaming simulation platform featuring **Y654 AI**.

> **Strict Policy Notice**:
> This platform is an educational simulation. Virtual points (VPOINT) only. No real money gambling, cash-outs, or deposits are supported.

---

## Repository Structure

```
.
├── backend/          # FastAPI backend services, AI engine & API routes
└── frontend/         # Frontend web assets (index.html, app.js, style.css)
```

---

## Y654 AI Features

- **AI Gaming Assistant (`/api/v1/ai/chat`)**:
  - Conversational AI offering mathematical breakdown of game odds and virtual dice probabilities.
  - Powered by built-in heuristic simulation engine with optional Google Gemini enhancement.
- **AI Bot Dice Challenge (`/api/v1/ai/dice-challenge`)**:
  - Play head-to-head against the Y654 AI Opponent Bot with customizable difficulty levels.
  - Staked entirely with educational virtual points.
- **AI Game Recommendations (`/api/v1/ai/recommendations`)**:
  - Dynamic game suggestions tailored to bankroll and player preferences.
- **AI Coaching & Performance Analysis (`/api/v1/ai/analyze-performance`)**:
  - Real-time skill rating assessment, score analytics, and strategic variance coaching.

---

## Quick Start

### Run Backend
```bash
cd backend
pip install -r requirements.txt  # fastapi, uvicorn, pydantic, pydantic-settings
uvicorn app.main:app --reload --port 8000
```

API documentation is available at `http://localhost:8000/docs`.

### Run Frontend
Open `frontend/index.html` in your browser or serve using a static web server:
```bash
cd frontend
python -m http.server 3000
```
