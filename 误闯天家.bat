@echo off
setlocal EnableExtensions EnableDelayedExpansion

rem Usage:
rem 1. Double-click this file to start the Wu-Chuang-Tian-Jia web app.
rem 2. Or run this file from cmd: call "误闯天家.bat"
rem 3. The script cd's to this project folder, creates the backend venv,
rem    handles port conflicts, starts backend + frontend, then opens browser.
rem 4. If startup fails, check run-logs\backend.out.log and run-logs\backend.err.log.

set "PROJECT_DIR=%~dp0"
cd /d "%PROJECT_DIR%"

set "BACKEND_DIR=%PROJECT_DIR%mis_enter_heaven_backend"
set "VENV_PY=%BACKEND_DIR%\.venv\Scripts\python.exe"
set "REQ_FILE=%BACKEND_DIR%\requirements.txt"
set "ENV_EXAMPLE=%BACKEND_DIR%\.env.example"
set "ENV_FILE=%BACKEND_DIR%\.env"
set "LOG_DIR=%PROJECT_DIR%run-logs"

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo [Wu-Chuang-Tian-Jia] Project: %PROJECT_DIR%

if exist "%VENV_PY%" goto check_deps

echo [Wu-Chuang-Tian-Jia] Creating backend virtual environment...
python -m venv "%BACKEND_DIR%\.venv"
if errorlevel 1 goto venv_failed

:check_deps
"%VENV_PY%" -c "import fastapi, uvicorn" >nul 2>nul
if not errorlevel 1 goto ensure_env

echo [Wu-Chuang-Tian-Jia] Installing backend dependencies...
"%VENV_PY%" -m pip install -r "%REQ_FILE%"
if errorlevel 1 goto deps_failed

:ensure_env
if exist "%ENV_FILE%" goto find_port_start
if not exist "%ENV_EXAMPLE%" goto find_port_start
copy "%ENV_EXAMPLE%" "%ENV_FILE%" >nul
echo [Wu-Chuang-Tian-Jia] Created default config: mis_enter_heaven_backend\.env

:find_port_start
set /a PORT=8000

:find_port
powershell -NoProfile -ExecutionPolicy Bypass -Command "$port=%PORT%; $used=Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue; if ($used) { exit 1 } else { exit 0 }" >nul 2>nul
if not errorlevel 1 goto start_server
echo [Wu-Chuang-Tian-Jia] Port %PORT% is busy, trying next port...
set /a PORT+=1
goto find_port

:start_server
set "URL=http://127.0.0.1:%PORT%/"
set "OUT_LOG=%LOG_DIR%\backend.out.log"
set "ERR_LOG=%LOG_DIR%\backend.err.log"
set "PID_FILE=%LOG_DIR%\backend.pid"

echo [Wu-Chuang-Tian-Jia] Starting backend and frontend at %URL%
powershell -NoProfile -ExecutionPolicy Bypass -Command "$p=Start-Process -FilePath '%VENV_PY%' -ArgumentList @('-m','uvicorn','app.main:app','--host','127.0.0.1','--port','%PORT%') -WorkingDirectory '%BACKEND_DIR%' -WindowStyle Hidden -PassThru -RedirectStandardOutput '%OUT_LOG%' -RedirectStandardError '%ERR_LOG%'; $p.Id | Set-Content -Path '%PID_FILE%' -Encoding UTF8"
if errorlevel 1 goto start_failed

echo [Wu-Chuang-Tian-Jia] Waiting for service readiness...
set /a TRY_COUNT=0

:wait_loop
set /a TRY_COUNT+=1
powershell -NoProfile -ExecutionPolicy Bypass -Command "try { $r=Invoke-WebRequest -UseBasicParsing -Uri '%URL%health' -TimeoutSec 2; if ($r.StatusCode -eq 200) { exit 0 } } catch { }; exit 1" >nul 2>nul
if not errorlevel 1 goto ready
if %TRY_COUNT% GEQ 60 goto timeout_failed
timeout /t 1 >nul
goto wait_loop

:ready
echo [Wu-Chuang-Tian-Jia] Service is ready. Opening browser: %URL%
start "" "%URL%"
echo [Wu-Chuang-Tian-Jia] Started. PID is recorded in run-logs\backend.pid.
exit /b 0

:venv_failed
echo [Wu-Chuang-Tian-Jia] Failed to create venv. Please install Python 3.11+.
exit /b 1

:deps_failed
echo [Wu-Chuang-Tian-Jia] Failed to install dependencies. Check network and pip config.
exit /b 1

:start_failed
echo [Wu-Chuang-Tian-Jia] Failed to start service. Check run-logs.
exit /b 1

:timeout_failed
echo [Wu-Chuang-Tian-Jia] Service did not become ready in time. Check run-logs.
exit /b 1
