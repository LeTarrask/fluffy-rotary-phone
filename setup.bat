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

REM Create data directories if they don't exist
set DATA_DIR=social_media_reporter\data
if not exist "%DATA_DIR%\thumbnails" mkdir "%DATA_DIR%\thumbnails"
if not exist "%DATA_DIR%\raw_responses" mkdir "%DATA_DIR%\raw_responses"

REM Initialize the SQLite database
set DB_FILE=%DATA_DIR%\reports.db
if not exist "%DB_FILE%" (
    echo Initializing the SQLite database at %DB_FILE%...
    sqlite3 "%DB_FILE%" "VACUUM;"
    echo Database created.
) else (
    echo Database already exists.
)

echo Setup complete. To activate the virtual environment, run: .venv\Scripts\activate.bat
