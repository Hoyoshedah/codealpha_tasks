# Task 2: Event Registration System

A REST API built with Django and Django REST Framework. Users can sign up, log in, browse events, register for an event, view their registrations and cancel them. Admins manage events in the Django admin panel.

## Features
- Token authentication (sign up, then log in to get a token)
- Public event list and event detail
- Register for an event, with a capacity limit and duplicate protection
- View and cancel your own registrations
- Admin panel for creating events

## Tech stack
Python 3.10, Django 5.2, Django REST Framework, SQLite

## Setup (Windows PowerShell)
```
cd task2_event_registration
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py createsuperuser
venv\Scripts\python.exe manage.py runserver
```
Add events at http://127.0.0.1:8000/admin/ (log in with the superuser).

## API endpoints
| Method | URL | Login needed | Description |
| ------ | --- | ------------ | ----------- |
| POST | /api/signup/ | No | Create an account |
| POST | /api/login/ | No | Get a token |
| GET | /api/events/ | No | List events |
| GET | /api/events/<id>/ | No | Event detail |
| POST | /api/events/<id>/register/ | Yes | Register for an event |
| DELETE | /api/events/<id>/register/ | Yes | Cancel your registration |
| GET | /api/my-registrations/ | Yes | List your registrations |

Send the token with each protected request in the header:
`Authorization: Token <your token>`

## Example
Sign up: `POST /api/signup/` with `{"username": "henry", "email": "h@example.com", "password": "testpass123"}`
Log in: `POST /api/login/` with `{"username": "henry", "password": "testpass123"}` returns `{"token": "..."}`

## Responses
- 201 registered, 204 cancelled
- 400 already registered or event full
- 401 missing or invalid token
- 404 event or registration not found