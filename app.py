import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

APP_VERSION = "v2"
db = SQLAlchemy()


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    course = db.Column(db.String(100), nullable=False)


def create_app(db_url=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url or os.getenv(
        "DATABASE_URL", "sqlite:///students.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        students = Student.query.order_by(Student.id).all()
        return render_template("index.html", students=students, version=APP_VERSION)

    @app.route("/add", methods=["POST"])
    def add():
        s = Student(
            name=request.form["name"],
            email=request.form["email"],
            course=request.form["course"],
        )
        db.session.add(s)
        db.session.commit()
        return redirect(url_for("index"))

    @app.route("/edit/<int:student_id>", methods=["GET", "POST"])
    def edit(student_id):
        s = db.get_or_404(Student, student_id)
        if request.method == "POST":
            s.name = request.form["name"]
            s.email = request.form["email"]
            s.course = request.form["course"]
            db.session.commit()
            return redirect(url_for("index"))
        return render_template("edit.html", s=s, version=APP_VERSION)

    @app.route("/delete/<int:student_id>", methods=["POST"])
    def delete(student_id):
        s = db.get_or_404(Student, student_id)
        db.session.delete(s)
        db.session.commit()
        return redirect(url_for("index"))

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000, debug=True)