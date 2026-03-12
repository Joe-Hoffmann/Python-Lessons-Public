from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

class Base(DeclarativeBase):
  pass
db = SQLAlchemy(model_class=Base)
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books-collection.db"
db.init_app(app)

class Books(db.Model):
  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  title: Mapped[str] = mapped_column(String(250), nullable=False, unique=True)
  author: Mapped[str] = mapped_column(String(250), nullable=False)
  rating: Mapped[float] = mapped_column(Float, nullable=False)

with app.app_context():
  db.create_all()

@app.route('/')
def home():
    with app.app_context():
        all_books = db.session.scalars(db.select(Books)).all()
    return render_template("index.html", books=all_books)

@app.route("/add", methods=['GET','POST'])
def add():
    if request.method == "POST":
        title = request.form['title']
        author = request.form['author']
        rating = request.form['rating']
        with app.app_context():
            book = Books(title=title,author=author,rating=rating)
            db.session.add(book)
            db.session.commit()
            all_books = db.session.scalars(db.select(Books)).all()
        return render_template("index.html", books=all_books)
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
  book_to_update = db.session.scalar(db.select(Books).where(Books.id == id))
  if request.method == "POST":
    new_rating = request.form['new_rating']
    with app.app_context():
      db.session.execute(db.update(Books).where(Books.id == id).values(rating=new_rating))
      db.session.commit()
      all_books = db.session.scalars(db.select(Books)).all()
    return render_template("index.html", books=all_books)
  return render_template("edit.html", book=book_to_update)

@app.route("/delete/<int:id>", methods=['GET'])
def delete(id):
  if request.method == "GET":
    with app.app_context():
      db.session.execute(db.delete(Books).where(Books.id == id))
      db.session.commit()
      all_books = db.session.scalars(db.select(Books)).all()
    return render_template("index.html", books=all_books)

if __name__ == "__main__":
  app.run(debug=True)

