@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python not found in PATH. Please install Python 3.10+ for Windows.
    pause
    exit /b 1
)

if not exist ".venv" (
    python -m venv .venv
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "RIC_christmas" RIC_christmas.py

echo.
echo Build finished. Executable location: dist\RIC_christmas.exe
pause
