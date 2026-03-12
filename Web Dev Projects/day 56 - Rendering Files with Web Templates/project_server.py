from flask import Flask, render_template

app = Flask(__name__)


#using html file to create web page, Flask requires the html file to be in a folder labeled "templates"
@app.route("/")
def home():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug = True)