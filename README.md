# AI-Based Dark Web Monitoring System

A production-ready MVP threat intelligence platform with a FastAPI backend, SQLite persistence, local rule-based AI threat engine, and a Vite React dashboard.

## Project Structure

```text
backend/
  ai_engine.py
  database.py
  main.py
  requirements.txt
  routes.py
  .env.example
frontend/
  index.html
  package.json
  postcss.config.js
  tailwind.config.js
  .env.example
  src/
    api/
      client.js
    components/
      AlertsPanel.jsx
      Analytics.jsx
      Header.jsx
      RiskCard.jsx
      SearchPanel.jsx
    pages/
      Dashboard.jsx
    App.jsx
    main.jsx
    styles.css
```

## Backend Setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend Setup

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

Open `http://localhost:5173`.

## API

- `GET /health`
- `GET /alerts`
- `POST /scan`

Example:

```json
{
  "query": "admin@example.com password leak database dump"
}
```

## Deployment

Frontend static build for Hostinger:

```bash
cd frontend
npm install
npm run build
```

Upload the generated `frontend/dist` folder contents to Hostinger. Set `VITE_API_URL` before building to your backend URL.

Backend for Railway or Render:

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Set `FRONTEND_ORIGIN` to your deployed frontend origin.
