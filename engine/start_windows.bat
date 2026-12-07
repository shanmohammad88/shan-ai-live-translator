@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.11 or newer and try again.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creating the local Python environment...
  python -m venv .venv
  if errorlevel 1 goto :error
)

".venv\Scripts\python.exe" -c "import fastapi, uvicorn, azure.cognitiveservices.speech, requests, dotenv, multipart" >nul 2>nul
if errorlevel 1 (
  echo Installing prototype dependencies...
  ".venv\Scripts\python.exe" -m pip install --upgrade pip
  if errorlevel 1 goto :error
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto :error
)

if not exist ".env" (
  copy ".env.example" ".env" >nul
  echo Created engine\.env. Add your provider keys before testing translation.
)

echo.
echo Starting SHAN AI Live Translator prototype...
echo Open http://127.0.0.1:8000 in Chrome or Edge.
echo Press Ctrl+C in this window to stop the server.
echo.
".venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
goto :end

:error
echo.
echo Setup failed. Check the Python installation and internet connection.
pause
exit /b 1

:end
endlocal
