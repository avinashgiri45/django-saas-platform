@echo off
REM Quick Setup Script for Django SaaS Project
REM This script sets up everything needed for testing

echo.
echo ========================================
echo  Django SaaS Quick Setup
echo ========================================
echo.

echo [1/4] Creating Superuser...
python manage.py createsuperuser

echo.
echo [2/4] Creating test tenant...
python manage.py setup_tenant --tenant-name "Acme Corp" --domain "acme.local"

echo.
echo [3/4] Creating groups and permissions...
python manage.py create_groups_permissions

echo.
echo [4/4] Creating subscription plans...
python manage.py create_plans

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Start server: python manage.py runserver
echo 2. Go to: http://127.0.0.1:8000/
echo 3. Follow: TESTING_GUIDE.md
echo.
pause
