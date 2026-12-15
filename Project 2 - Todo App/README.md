# Neon Todo App

A futuristic, dark-themed to-do list built with Flask and SQLite. Add tasks, mark them done (with confetti 🎉), delete them, and watch a glowing progress bar fill up.

## Features

- Add, complete / undo and delete tasks
- Tasks stored in SQLite using Flask-SQLAlchemy
- Server-side validation with flash messages (empty or too-long tasks)
- Progress bar calculated in the Jinja template
- Glassmorphism UI: neon glow, animated background, staggered card animations
- Confetti when a task is completed (canvas-confetti via CDN)
- Accessible: form label, visible keyboard focus, `prefers-reduced-motion` support
- Responsive layout

## Tech stack

Python, Flask, Flask-SQLAlchemy (SQLite), Jinja2, HTML, CSS, vanilla JavaScript, python-dotenv

## What I practiced

- Post/Redirect/Get pattern and `flash()` messages
- Changing data only through POST routes (never GET)
- SQLAlchemy 2.0 style lookups with `db.session.get()`
- Keeping the secret key and debug mode in a `.env` file
- Template inheritance and serving static files with `url_for('static', ...)`
- CSS: variables, `backdrop-filter`, pseudo-elements, `@keyframes`
- JavaScript: DOM events, `preventDefault`, `data-` attributes, loading a library from a CDN

## Project structure

```
Project 2 - Todo App/
├── app.py
├── requirements.txt
├── .env.example
├── static/
│   └── css/
│       └── styles.css
└── templates/
    ├── base.html
    └── home.html
```

## Run locally

```bash
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
python -m pip install -r requirements.txt
copy .env.example .env         # macOS/Linux: cp .env.example .env
python app.py
```

Put your own value in `.env` for `SECRET_KEY`. You can generate one with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Then open http://127.0.0.1:5000

## Notes

- The SQLite database (`instance/todo.db`) is created automatically on the first run and is not committed to Git.
- `FLASK_DEBUG=1` in `.env` turns on debug mode for local development. Leave it out (or set it to 0) anywhere else.
