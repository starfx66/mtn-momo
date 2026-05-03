#!/bin/bash

# Install requirements if not already present
pip install -r requirements.txt

# Collect static files
python3 manage.py collectstatic --noinput --clear

echo "Static files collection completed."
