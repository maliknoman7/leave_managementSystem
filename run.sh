#!/bin/bash
echo "Setting up Leave Management System..."
pip install django --quiet
python manage.py migrate --run-syncdb
echo "Starting server at http://127.0.0.1:8000"
python manage.py runserver
