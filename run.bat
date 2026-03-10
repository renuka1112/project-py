@echo off
REM CaptureMoments Photography Booking Platform - Windows Setup & Run Script

echo.
echo ====================================================
echo   CaptureMoments Photography Booking Platform
echo ====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Create database and sample data
echo.
echo Creating database and sample data...
python populate_sample_data.py

REM Run the application
echo.
echo ====================================================
echo   Starting CaptureMoments Application...
echo ====================================================
echo.
echo   The application will be available at:
echo   http://localhost:5000
echo.
echo   Sample Login Credentials:
echo   - Client: john_smith / password123
echo   - Photographer: photographer_sarah / password123
echo.
echo   Press Ctrl+C to stop the server
echo ====================================================
echo.

python app.py

pause
