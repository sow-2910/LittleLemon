LITTLE LEMON — BACK-END CAPSTONE PROJECT
========================================

GitHub repository:
https://github.com/sow-2910/LittleLemon

Overview
--------
This project uses Django, Django REST Framework, and MySQL. It serves the
Little Lemon website, exposes Menu and Table Booking APIs, provides user
registration and token-based authentication, and includes automated tests.

Base URL (when running locally)
-------------------------------
http://127.0.0.1:8000

API paths for peer review
-------------------------
1. Homepage (static HTML served by Django)
   GET    /

2. Menu API
   GET    /restaurant/menu/items            List menu items
   POST   /restaurant/menu/items            Add a menu item
   GET    /restaurant/menu/items/<id>       Retrieve one menu item
   PUT    /restaurant/menu/items/<id>       Update a menu item
   DELETE /restaurant/menu/items/<id>       Delete a menu item

   Example menu POST body (JSON):
   {
     "title": "Test Pizza",
     "price": "15.99",
     "inventory": 10
   }

3. Table Booking API (authentication required)
   GET    /restaurant/booking/tables        List bookings
   POST   /restaurant/booking/tables        Create a booking
   GET    /restaurant/booking/tables/<id>   Retrieve one booking
   PUT    /restaurant/booking/tables/<id>   Update a booking
   PATCH  /restaurant/booking/tables/<id>   Partially update a booking
   DELETE /restaurant/booking/tables/<id>   Delete a booking

   Example booking POST body (JSON):
   {
     "name": "Test Customer",
     "no_of_guests": 2,
     "bookingDate": "2026-12-15"
   }

4. Registration and authentication
   POST   /auth/users/                      Register a user (Djoser)
   POST   /auth/token/login/                Obtain a token (Djoser)
   POST   /auth/token/logout/               Invalidate a token (Djoser)
   POST   /api-token-auth/                  Obtain a token (DRF)

   Example registration body (JSON):
   {
     "username": "reviewer_example",
     "password": "CHOOSE_YOUR_OWN_PASSWORD"
   }

   Example token-login body (JSON):
   {
     "username": "reviewer_example",
     "password": "CHOOSE_YOUR_OWN_PASSWORD"
   }

   For secured requests, set this HTTP header:
   Authorization: Token <your_token>

   NOTE: Default Django REST Framework TokenAuthentication requires the
   word "Token" before the token value, not "Bearer".

5. Django administration
   GET    /admin/

Running locally
---------------
1. Install Python, MySQL, and project dependencies. From the repository root:

   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt

2. Prepare a local MySQL database named LittleLemon and a MySQL account
   named littlelemon_app with access to that database. Configure its
   password in the MYSQL_PASSWORD environment variable in your terminal:

   read -s MYSQL_PASSWORD
   echo
   export MYSQL_PASSWORD

   Enter the password when prompted. Do not commit passwords or tokens.

3. Apply migrations and start the development server:

   python manage.py migrate
   python manage.py runserver

4. Use Insomnia, curl, or the Django REST Framework browsable API to test
   the paths above. The Booking endpoints require authentication.

Automated tests
---------------
Run from the repository root:

   python manage.py test

The tests cover the Menu model string representation and Menu API listing.
Django uses a separate temporary MySQL test database for these tests;
the database account must have permissions to create/use that test database.

Notes for reviewers
-------------------
- The URLs above are local development URLs, not publicly hosted endpoints.
  Clone the repository and run the Django server before testing.
- IDs in paths such as <id> should be replaced with actual record IDs.
- Avoid deleting existing sample records; create and delete a temporary
  test menu item or booking instead.
- API responses and allowed methods depend on the active authentication
  configuration and the deployed project version.
- Credentials and authentication tokens are not included in this file.
