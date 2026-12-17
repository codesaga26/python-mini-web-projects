# Note App

A simple note-taking web app built with Flask and SQLite. Create notes, edit them and delete them, with server-side validation and clear feedback messages.

## Features

- Add, edit and delete notes
- Notes stored in SQLite using Flask-SQLAlchemy
- Server-side validation: empty and too-long titles are rejected with flash messages
- Unknown note ids return a proper 404 page instead of crashing
- Each note stores the date it was created
- Clean, responsive card layout

## Tech stack

Python, Flask, Flask-SQLAlchemy (SQLite), Jinja2, HTML, CSS, python-dotenv

## What I practiced

- Structuring a Flask project as a package with an **application factory** (`create_app()`)
- Splitting routes into a **Blueprint**
- Post/Redirect/Get pattern and `flash()` messages
- Validating user input on the server (`.get()`, `.strip()`, length checks)
- Returning a 404 with `abort(404)` for missing records
- SQLAlchemy 2.0 style lookups with `db.session.get()`
- Keeping the secret key out of the code with a `.env` file

## Project structure

```
Project 3 - Note App/
├── run.py
├── requirements.txt
├── .env.example
├── app/
│   ├── __init__.py     # create_app() factory
│   ├── models.py       # Note model
│   └── routes.py       # Blueprint with all routes
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── home.html
    └── edit.html
```

## Run locally

```bash
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
python -m pip install -r requirements.txt
copy .env.example .env         # macOS/Linux: cp .env.example .env
python run.py
```

Put your own value in `.env` for `SECRET_KEY`. You can generate one with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Then open http://127.0.0.1:5000

## Notes

- The SQLite database (`instance/notes.db`) is created automatically on the first run and is not committed to Git.
- If you change the `Note` model later, delete the old database file (or use a migration tool) because `db.create_all()` does not add new columns to an existing table.
