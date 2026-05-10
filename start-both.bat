@echo off
echo Starting Both Servers...
echo.
echo This will open 2 separate windows:
echo - Backend on http://localhost:8000
echo - Frontend on http://localhost:3000
echo.
pause

start "Backend Server" cmd /k "cd backend && uvicorn main:app --reload"
timeout /t 3 /nobreak >nul
start "Frontend Server" cmd /k "cd frontend && npm.cmd install && npm.cmd run dev"

echo.
echo Both servers are starting in separate windows!
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
pause
