@echo off
title MediLens AI
cd /d "%~dp0"

set "PY="
py -3 -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1 && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1 && set "PY=python"
if not defined PY if exist "%LocalAppData%\Programs\Python\Python312\python.exe" set PY="%LocalAppData%\Programs\Python\Python312\python.exe"
if defined PY goto venv

echo Installing Python...
winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
set PY="%LocalAppData%\Programs\Python\Python312\python.exe"
if not exist %PY% goto nopython

:venv
venv\Scripts\python.exe -c "import sys" >nul 2>&1 && goto deps
if exist venv rmdir /s /q venv
echo Creating environment...
%PY% -m venv venv
if errorlevel 1 goto fail

:deps
echo Checking libraries (first run takes a few minutes)...
venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail

if exist "%ProgramFiles%\Tesseract-OCR\tesseract.exe" goto tess
where tesseract >nul 2>&1 && goto env
echo Installing Tesseract OCR (click Yes if Windows asks)...
winget install -e --id UB-Mannheim.TesseractOCR --accept-package-agreements --accept-source-agreements

:tess
set "PATH=%PATH%;%ProgramFiles%\Tesseract-OCR"

:env
if exist .env goto run
copy .env.example .env >nul
echo Paste your Groq API key in Notepad, save, then close it.
notepad .env

:run
venv\Scripts\python.exe run.py
pause
exit /b

:nopython
echo Could not install Python. Install it from python.org, then run START.bat again.
pause
exit /b 1

:fail
echo Setup failed. Check your internet connection and the error above.
pause
exit /b 1
