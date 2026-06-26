# Student Management System

## Startup Instructions

### 1. Setup the Python environment

Open PowerShell in the project root and run:

```powershell
.\setup.ps1
```

This will create or activate the local `.venv` and install the backend requirements from `backend/requirements.txt`.

### 2. Start the application

After setup, run:

```powershell
.\start.ps1
```

Then open the app in your browser:

- http://127.0.0.1:5000/login

### 3. VS Code task support

Use the VS Code command palette to run tasks:

- `Tasks: Run Task`
- Select `Setup Python Environment` or `Start Student Management App`

### Notes

- The Flask server entrypoint is `backend/app.py`.
- The frontend pages live in `frontend/`.
- The static files are served from `static/`.
