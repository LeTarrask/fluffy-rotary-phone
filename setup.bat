@echo off
echo Setting up the Social Media Reporter...

REM Create a virtual environment
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate the virtual environment
call .venv\Scripts\activate

REM Install Python dependencies
echo Installing Python dependencies from requirements.txt...
pip install -r social_media_reporter\requirements.txt

REM Install Playwright browsers and dependencies
echo Installing Playwright browsers...
python -m playwright install
echo Installing Playwright system dependencies...
python -m playwright install-deps

REM Initialize the SQLite database
echo Initializing the SQLite database...
python social_media_reporter\src\core\db_setup.py

echo Setup complete. To activate the virtual environment, run: .venv\Scripts\activate.bat
