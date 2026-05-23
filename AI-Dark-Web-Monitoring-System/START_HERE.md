# Start Here

Open this folder in Visual Studio Code.

## 1. Start Backend

Open a VS Code terminal:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend URL:

```text
http://localhost:8000
```

API docs:

```text
http://localhost:8000/docs
```

## 2. Start Frontend

Open a second VS Code terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## Optional VS Code Tasks

Press `Ctrl+Shift+P`, choose `Tasks: Run Task`, then use:

- `Backend: Install Dependencies`
- `Backend: Run FastAPI`
- `Frontend: Install Dependencies`
- `Frontend: Run Vite`
