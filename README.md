# SDMS - Secure Dance Studio Management System

A secure web-based application built with Django for a performance and dance group. It allows administrators, coaches and artists to manage members, attendance, injuries, leave and performance through role-based personal accounts.

## Features
- Two-factor authentication (email OTP)
- Math captcha and brute-force lockout
- Role-based access control (Admin, Coach, Artist)
- Attendance, injury, leave and activity management
- Security audit logging
- UK GDPR-aware age validation (7-70)

## Tech Stack
- Python / Django
- SQLite
- Bootstrap 5

## Running Locally
1. Create and activate a virtual environment
2. pip install -r requirements.txt
3. python manage.py migrate
4. python manage.py runserver
5. Open http://127.0.0.1:8000

## Author
Rizwan Ahamed
