from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Note

main = Blueprint("main", __name__)

@main.route("/")
def home():
    query = db.select(Note).order_by(Note.created_at.desc(), Note.id.desc())
    notes = db.session.scalars(query).all()
    return render_template('home.html', notes=notes)

@main.route("/add", methods=["POST"])
def add():
    title = request.form.get("title","").strip()
    description = request.form.get("description","").strip()

    if not title:
        flash("Please enter some title!!", "error")

    elif len(title) > 40:
        flash("Title too long!!", "error")

    else:
        title = title[0].upper() + title[1:]

        newNote = Note(
            title=title,
            description=description
        )

        db.session.add(newNote)
        db.session.commit()

        flash("Note Added Successfully!!", "success")
    return redirect(url_for('main.home'))

@main.route("/edit/<int:id>", methods=["POST", "GET"])
def edit(id):
    note = db.session.get(Note, id)

    if not note:
        flash("404 Not Found", "error")
        return redirect(url_for('main.home'))

    if request.method == "POST":

        title = request.form.get('title',"").strip()
        description = request.form.get("description","").strip()

        if not title:
            flash("Please enter some title!!", "error")
            return redirect(url_for('edit.html'), id=id)
        
        elif len(title) > 40:
            flash("Title too long!!", "error")
            return redirect(url_for('edit.html'), id=id)
    
        else:
            title = title[0].upper() + title[1:]

            note.title = title
            note.description = description
            
            db.session.commit()

            flash("Edited Successfully", "success")

        return redirect(url_for('main.home'))

    return render_template('edit.html', note=note)

@main.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    note = db.session.get(Note, id)

    if note:
        db.session.delete(note)
        db.session.commit()

    return redirect(url_for('main.home'))
