#!/bin/bash
set -e

# Ensure we're in the tests directory
cd "$(dirname "$0")"

# Create virtual environment if not exists
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Run tests with coverage
pytest \
    --verbose \
    --capture=no \
    --doctest-modules \
    --cov=token_doctor \
    --cov-report=term-missing \
    --cov-report=html:coverage_report

# Deactivate virtual environment
deactivate