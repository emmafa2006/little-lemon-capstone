Little Lemon - Backend API (Django)

Quickstart:
1. Create and activate a virtual environment:
   python -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   .venv\Scripts\activate    # Windows
2. Install dependencies:
   pip install -r requirements.txt
3. If you prefer PyMySQL (no mysqlclient), open little_lemon/__init__.py and ensure pymysql.install_as_MySQLdb() is present.
4. Configure the DATABASES section in little_lemon/settings.py to match your MySQL credentials.
5. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
6. Create superuser:
   python manage.py createsuperuser
7. Run server:
   python manage.py runserver
8. Test API endpoints (example):
   GET /api/menu/
   POST /api/registration/
   POST /api/token/
   GET/POST /api/bookings/

Notes:
- Read the inline comments inside settings.py and other files for guidance.
- If using PyMySQL, ensure `pip install PyMySQL` and the __init__ file contains the install line.
