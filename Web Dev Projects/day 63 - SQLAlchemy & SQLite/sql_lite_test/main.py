# import sqlite3

# db = sqlite3.connect("books-collections.db")
# cursor = db.cursor()

# #cursor.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title varchar(250) NOT NULL UNIQUE, author varchar(250) NOT NULL, rating FLOAT NOT NULL)")

# #cursor.execute("INSERT INTO books VALUES(1, 'Test Title', 'Test Author', '7.5')")
# db.commit()

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

app = Flask(__name__)
# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///new-books-collection.db"
# initialize the app with the extension
db.init_app(app)

class Books(db.Model):
  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  title: Mapped[str] = mapped_column(String(250), nullable=False, unique=True)
  author: Mapped[str] = mapped_column(String(250), nullable=False)
  rating: Mapped[float] = mapped_column(Float, nullable=False)

with app.app_context():
  db.create_all()

#Creating a record in the database
with app.app_context():
  book = Books(id=1,title='test',author='test',rating=5.5)
  db.session.add(book)
  db.session.commit()

#Reading the database
with app.app_context():
  result = db.session.execute(db.select(Books).order_by(Books.title))
  all_books = result.scalars()

#Reading a particular record from the database
with app.app_context():
  book = db.session.execute(db.select(Books).where(Books.title == "Harry Potter")).scalar()

#Update a record in the database
with app.app_context():
  book_to_update = db.session.execute(db.select(Books).where(Books.title == "Harry Potter")).scalar()
  book_to_update.title = "Harry Potter and the Chamber of Secrets"
  db.session.commit()

#Update a record by Primary Key
book_id = 1
with app.app_context():
  book_to_update = db.session.execute(db.select(Books).where(Books.id == book_id)).scalar()
  book_to_update.title = "Harry Potter and the Goblet of Fire"
  db.session.commit()

#Delete a particular record from the database
book_id = 1
with app.app_context():
  book_to_delete = db.session.execute(db.select(Books).where(Books.id == book_id)).scalar()
  db.session.delete(book_to_delete)
  db.session.commit()