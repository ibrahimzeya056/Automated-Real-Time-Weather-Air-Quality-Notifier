@echo off
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies. Please ensure Python and pip are installed and in your PATH.
    pause
    exit /b
)

if "%OPENWEATHER_API_KEY%"=="" (
    set /p OPENWEATHER_API_KEY="Enter your OpenWeather API Key: "
)

echo Running Weather Notifier...
python weather_notifier.py
pause
