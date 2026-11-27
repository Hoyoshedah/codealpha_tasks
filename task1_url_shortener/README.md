# URL Shortener (CodeAlpha Backend Task 1)

A simple URL shortener built with Flask and SQLite. Paste a long URL, get a short link, and the short link redirects to the original.

## Features

- API endpoint that accepts a long URL and generates a unique 6-character short code
- Short code and original URL stored in a SQLite database
- Redirect route that sends the user from the short link to the original URL
- Click counter for each short link
- Input validation (invalid URLs are rejected with a clear error)
- Simple web page to shorten links and copy the result

## Tech Stack

- Python 3, Flask
- SQLite
- HTML, CSS, JavaScript (frontend)

## How to Run

1. Clone the repository and run `cd codealpha_tasks/task1_url_shortener`.
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Start the server:
   ```
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## API Endpoints

### POST /api/shorten

Send a JSON body:

```json
{ "url": "https://www.wikipedia.org" }
```

Response (201):

```json
{
  "short_code": "aB3x9Z",
  "short_url": "http://127.0.0.1:5000/aB3x9Z",
  "original_url": "https://www.wikipedia.org"
}
```

Returns 400 if the URL is invalid.

### GET /<short_code>

Redirects to the original URL. Returns 404 if the code does not exist.

## Database

SQLite file `urls.db` is created automatically on first run. Table `urls` has: id, short_code (unique), original_url, clicks, created_at.

## Possible Improvements

- Custom short codes and link expiry dates
- User accounts and per-user link history
- Rate limiting to prevent abuse
- Production server (e.g. gunicorn) instead of Flask debug mode
