from flask import Flask

app = Flask(__name__)

def make_bold(func):
    def wrapper():
        return "<b>" + func() + "</b>" #Apparently this cant be done with a f string
    return wrapper

def make_italisized(func):
    def wrapper():
        return "<em>" + func() + "</em>" #Apparently this cant be done with a f string
    return wrapper

def make_underlined(func):
    def wrapper():
        return "<u>" + func() + "</u>" #Apparently this cant be done with a f string
    return wrapper

@app.route('/')
def hello_world():
    return '<h1 style="text-align: center">Hello, World!</h1> \
            <p>This is a paragraph</p>'


@app.route("/bye")
@make_bold
@make_italisized
@make_underlined
def say_bye():
    return "Bye"


# The <> brackets set a variable to fit a value to
@app.route("/username/<name>")
def greet(name):
    return f"Hello {name}"

#Advanced Python Decorator Functions

class User:
    def __init__(self, name):
        self.name = name
        self.is_logged_in = False

def is_authenticated_decorator(function):
    def wrapper(*args,**kwargs):
        if args[0].is_logged_in == True:
            function()
    return wrapper

@is_authenticated_decorator
def create_blog_post(user):
    print(f"This is {user.name}'s new blog post.")

new_user = User("Joe")
new_user.is_logged_in = True
create_blog_post(new_user)


if __name__ == "__main__":
    app.run(debug=True)
