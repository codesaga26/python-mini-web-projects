import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"

db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    isCompleted = db.Column(db.Boolean, default=False)

@app.route("/")
def home():
    tasks = Task.query.all()
    return render_template('home.html', tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title","").strip()
    
    if not title:
        flash("Task can't be empty.", "error")
    elif len(title) > 50:
        flash("Task is too long (max 50 characters).", "error")
    else:
        title = title[0].upper() + title[1:]
        db.session.add(Task(title=title))
        db.session.commit()
        flash("Task added!", "success")

    return redirect(url_for('home'))

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    task = db.session.get(Task, id)
    if task:
        db.session.delete(task)
        db.session.commit()

    return redirect(url_for('home'))

@app.route("/complete/<int:id>", methods=["POST"])
def complete(id):
    task = db.session.get(Task, id)
    if task:
        task.isCompleted = not task.isCompleted
        db.session.commit()

    return redirect(url_for('home'))
    
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
