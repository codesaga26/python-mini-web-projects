# Greet App

A small Flask app: enter your name and get a greeting.

## What I practiced
- Flask routes and Jinja templates
- Post/Redirect/Get pattern with `flash()` messages
- Server-side validation
- Accessible forms (labels, focus styles)
- Keeping secrets out of code with `.env`

## Run locally

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env         # then put your own SECRET_KEY inside
python app.py
```

Generate a secret key with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Open http://127.0.0.1:5000
