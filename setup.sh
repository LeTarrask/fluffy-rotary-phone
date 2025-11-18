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

# Install Playwright browsers and dependencies
echo "Installing Playwright browsers..."
python -m playwright install
echo "Installing Playwright system dependencies..."
python -m playwright install-deps

# Initialize the SQLite database
echo "Initializing the SQLite database..."
python social_media_reporter/src/core/db_setup.py

echo "Setup complete. To activate the virtual environment, run: source .venv/bin/activate"
