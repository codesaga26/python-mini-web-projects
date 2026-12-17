import os
from flask import Flask
from dotenv import load_dotenv

from app.models import db
from app.routes import main

load_dotenv()

def create_app():
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
    db.init_app(app)
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()
        
    return app
