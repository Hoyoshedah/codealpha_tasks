# # Task 4: Job Board Platform (folder: task3_job_board)

A REST API built with Django and Django REST Framework. Employers post jobs, and job seekers search for jobs and apply. Employers can see the applications they received.

## Features
- Token authentication (sign up, then log in to get a token)
- Public job list and job detail
- Search jobs by title and location with query parameters
- Logged-in users can post jobs
- Apply to a job with a cover letter (no duplicate applications, and you cannot apply to your own job)
- View your own applications
- View applications received on the jobs you posted
- Admin panel for managing jobs and applications

## Tech stack
Python 3.10, Django 5.2, Django REST Framework, SQLite

## Setup (Windows PowerShell)
```
cd task3_job_board
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py createsuperuser
venv\Scripts\python.exe manage.py runserver
```
The admin panel is at http://127.0.0.1:8000/admin/

## API endpoints
| Method | URL | Login needed | Description |
| ------ | --- | ------------ | ----------- |
| POST | /api/signup/ | No | Create an account |
| POST | /api/login/ | No | Get a token |
| GET | /api/jobs/ | No | List jobs (optional `?title=` and `?location=`) |
| POST | /api/jobs/ | Yes | Post a job |
| GET | /api/jobs/<id>/ | No | Job detail |
| POST | /api/jobs/<id>/apply/ | Yes | Apply to a job |
| GET | /api/my-applications/ | Yes | Jobs I applied to |
| GET | /api/received-applications/ | Yes | Applications to my jobs |

Send the token with each protected request in the header:
`Authorization: Token <your token>`

## Examples
Post a job: `POST /api/jobs/` with
`{"title": "Python Developer", "company": "Zamtel", "description": "Build backend APIs", "location": "Lusaka", "salary": "K15000"}`

Search: `GET /api/jobs/?title=python&location=lusaka`

Apply: `POST /api/jobs/1/apply/` with `{"cover_letter": "I would love this role."}`

## Responses
- 201 created, 400 duplicate application or applying to your own job
- 401 missing or invalid token
- 404 job not found