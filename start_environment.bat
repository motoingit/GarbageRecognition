@echo off
echo Booting Smart Garbage Ecosystem...

:: 1. Git Terminal (Root Folder)
start cmd /k "title Git Version Control && cd /d %~dp0"

:: 2. Dependencies & Library Terminal (Root Folder)
start cmd /k "title Library Installs && cd /d %~dp0"

:: 3. Frontend Next.js Server (Frontend Folder)
start cmd /k "title Frontend Next.js && cd /d %~dp0\frontend && npm run dev"

:: 4. Backend FastAPI Server (Backend Folder)
start cmd /k "title Backend API Server && cd /d %~dp0\backend && python api_server.py"

:: 5. AI Detection Pipeline (Backend Folder)
start cmd /k "title AI Vision Pipeline && cd /d %~dp0\backend && python run_laptop_cam.py"

echo Successfully deployed 5 ecosystem terminals!
exit
