# DTI412 Lab 06 — RESTful API with Django REST Framework

A complete starter project implementing the Lab 06 Smart Internship Management API.

## 1. Setup

```bash
python -m venv venv
```

Activate it:

- Windows: `venv\\Scripts\\activate`
- macOS/Linux: `source venv/bin/activate`

Install packages:

```bash
python -m pip install -r requirements.txt
```

## 2. Database and admin user

```bash
python manage.py makemigrations internships
python manage.py migrate
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/api/v1/internships/`.

## 3. Authentication

The API requires an authenticated user because each internship request is associated with the logged-in student. In Postman, use **Authorization → Basic Auth** and enter the superuser username and password created above. The browser's DRF login is available at `/api-auth/login/`.

## 4. API endpoints

| Method | URL | Purpose | Expected status |
|---|---|---|---|
| GET | `/api/v1/internships/` | List internship requests | 200 |
| POST | `/api/v1/internships/` | Create an internship request | 201 |
| GET | `/api/v1/internships/<id>/` | Retrieve one request | 200 |
| PUT | `/api/v1/internships/<id>/` | Fully update a request | 200 |
| PATCH | `/api/v1/internships/<id>/` | Partially update a request | 200 |
| DELETE | `/api/v1/internships/<id>/` | Delete a request | 204 |

### Example POST JSON

```json
{
  "company_name": "ABC Technology",
  "position": "Software Intern",
  "start_date": "2027-01-10",
  "end_date": "2027-04-10"
}
```

The logged-in user is assigned automatically. `status`, `id`, `student_username`, and `created_at` are read-only.

## 5. Optional lab challenges

The serializer validates that `start_date` is earlier than `end_date`. The list endpoint also supports filtering, for example:

`GET /api/v1/internships/?status=APPROVED`

## 6. Project structure

```text
DTI412_Lab06_Full_Code/
├── manage.py
├── requirements.txt
├── README.md
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── accounts/
│   ├── __init__.py
│   └── apps.py
└── internships/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── views_apiview.py
    ├── urls.py
    └── migrations/
        └── __init__.py
```

`views_apiview.py` demonstrates the explicit APIView version from the lab. The active URLs use the refactored Generic Views version.
