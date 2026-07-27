@echo off
title World Cup Simulator

echo.
echo ============================
echo    World Cup Simulator
echo ============================
echo.
echo Launching Streamlit...
echo.
echo (Press CTRL + C to stop server)
echo.

cd /d "%~dp0"

call .venv\Scripts\activate

python main.py

echo.
echo Server stopped.
pause