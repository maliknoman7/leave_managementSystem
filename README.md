# Leave Management System

A simple Django-based Leave Management System with full CRUD operations.

## Quick Start

### Option 1 — Linux/Mac
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Then open: http://127.0.0.1:8000

### Option 2 — Windows
Double-click `run.bat`

## Features
- Dashboard with stats (total employees, pending/approved/rejected leaves)
- Employee management (Add, Edit, Delete)
- Leave request management (Apply, Edit, Delete, Update Status)
- Responsive design — works on all screen sizes
- Filter leave requests by status
- SQLite database (no extra setup needed)

## Admin Panel
```bash
python manage.py createsuperuser
```
Then visit: http://127.0.0.1:8000/admin
