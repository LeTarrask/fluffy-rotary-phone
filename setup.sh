#!/bin/bash

echo "Setting up the Social Media Reporter..."

# Create a virtual environment
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate the virtual environment
source .venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies from requirements.txt..."
pip install -r social_media_reporter/requirements.txt

# Create data directories if they don't exist
DATA_DIR="social_media_reporter/data"
mkdir -p "$DATA_DIR/thumbnails"
mkdir -p "$DATA_DIR/raw_responses"

# Initialize the SQLite database
DB_FILE="$DATA_DIR/reports.db"
if [ ! -f "$DB_FILE" ]; then
    echo "Initializing the SQLite database at $DB_FILE..."
    sqlite3 "$DB_FILE" "VACUUM;"
    echo "Database created."
else
    echo "Database already exists."
fi

echo "Setup complete. To activate the virtual environment, run: source .venv/bin/activate"
