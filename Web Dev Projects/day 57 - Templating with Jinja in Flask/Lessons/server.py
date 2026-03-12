from flask import Flask, render_template
import random
from datetime import datetime
import requests

app = Flask(__name__)


#using html file to create web page, Flask requires the html file to be in a folder labeled "templates"
@app.route("/")
def home():
    year = datetime.now().year
    random_number = random.randint(1,10)
    return render_template('index.html', num = random_number, year = year)

@app.route("/guess/<name>")
def guess(name):
    gender_url = f"https://api.genderize.io?name={name}"
    age_url = f"https://api.agify.io?name={name}"
    gender_response = requests.get(gender_url)
    age_response = requests.get(age_url)
    gender_data = gender_response.json()
    age_data = age_response.json()
    gender = gender_data["gender"]
    age = age_data["age"]
    return render_template('guess.html', name=name, gender = gender, age = age)

@app.route("/blog")
def get_blog():
    blog_url = "https://www.npoint.io/docs/c790b4d5cab58020d391"
    response = requests.get(blog_url)
    all_posts = response.json()
    return render_template("blog.html", posts = all_posts)

if __name__ == "__main__":
    app.run(debug = True)