from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

headers = {
  "accept": "application/json",
      "Authorization": "Bearer API key from website"
}


# CREATE DB
class Base(DeclarativeBase):
  pass
db = SQLAlchemy(model_class=Base)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies-collection.db"
db.init_app(app)

# CREATE TABLE
class Movies(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False, unique=True)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    ranking: Mapped[int] = mapped_column(Integer, nullable=False)
    review: Mapped[str] = mapped_column(String(250), nullable=False)
    img_url: Mapped[str] = mapped_column(String(250), nullable=False)

class UpdateMovie(FlaskForm):
  new_rating = StringField('Your Rating Out of 10', validators=[DataRequired()])
  new_review = StringField('Your Review', validators=[DataRequired()])
  submit = SubmitField('Done')

class GetMovie(FlaskForm):
   get_movie = StringField('Enter the title of the Movie', validators=[DataRequired()])
   submit = SubmitField('Add Movie')

with app.app_context():
  db.create_all()

@app.route("/")
def home():
    with app.app_context():
        list_movies = db.session.scalars(db.select(Movies).order_by(Movies.rating.desc())).all()
        new_ranking = 1
        for movie in list_movies:
          db.session.execute(db.update(Movies).where(Movies.rating == movie.rating).values(ranking=new_ranking))
          new_ranking+= 1
        all_movies = db.session.scalars(db.select(Movies).order_by(Movies.rating.desc())).all()
    return render_template("index.html", movies=all_movies)

@app.route("/edit/<int:id>", methods=['GET','POST'])
def update(id):
  form = UpdateMovie()
  if form.validate_on_submit():
    with app.app_context():
      db.session.execute(db.update(Movies).where(Movies.id == id).values(rating=form.new_rating.data))
      db.session.execute(db.update(Movies).where(Movies.id == id).values(review=form.new_review.data))        
      db.session.commit()
      return redirect(url_for('home'))
  return render_template('edit.html', form=form)   

@app.route("/delete/<int:id>", methods=['GET','POST'])
def delete(id):
  if request.method == "GET":
    with app.app_context():
      db.session.execute(db.delete(Movies).where(Movies.id == id))      
      db.session.commit()
    return redirect(url_for('home'))
 
@app.route("/add", methods=['GET','POST'])
def add():
  form = GetMovie()
  if form.validate_on_submit():
    url = f"https://api.themoviedb.org/3/search/movie?query={form.get_movie.data}&language=en-US&page=1"
    response = requests.get(url, headers=headers)
    movie_data = response.json()
    return render_template("select.html", movies=movie_data)
  return render_template("add.html", form=form)

@app.route("/select/<int:id>", methods=['GET','POST'])
def select(id):
  url = f"https://api.themoviedb.org/3/movie/{id}?language=en-US"
  response = requests.get(url, headers=headers)
  movie_data = response.json()
  if request.method == "GET":
    with app.app_context():
      movie = Movies(title=movie_data['title'],year=movie_data['release_date'],description = movie_data['overview'], rating = 0, ranking = "None", review = "", img_url = f"https://image.tmdb.org/t/p/w500/{movie_data['poster_path']}")
      db.session.add(movie)
      db.session.commit()
      return redirect(url_for('update', id = movie.id))
  return redirect(url_for('home'))
 

if __name__ == '__main__':
    app.run(debug=True)
