from flask import Flask, render_template, request, url_for, redirect, flash, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String
from flask_login import UserMixin, login_user, LoginManager, login_required, current_user, logout_user

# CREATE DATABASE
class Base(DeclarativeBase):
    pass
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key-goes-here'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return db.get_or_404(User, user_id)

# CREATE TABLE IN DB
class User(UserMixin, db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(100))
    name: Mapped[str] = mapped_column(String(1000))

with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/register', methods=['GET','POST'])
def register():
    error = None
    if request.method == 'POST':
        entered_email = request.form.get('email')
        check_existing_email = User.query.filter_by(email=entered_email).first()
        if check_existing_email:
            error = 'Email is already registered'
            return render_template('login.html', error = error)
        else:
            new_user = User(email=request.form.get('email'), password=generate_password_hash(request.form.get('password'), method='pbkdf2:sha256', salt_length=8), name=request.form.get('name'))
            db.session.add(new_user)
            db.session.commit()
            return redirect(url_for('login'))
    return render_template("register.html", error = error)


@app.route('/login', methods=['GET','POST'])
def login():
    error = None
    if request.method == "POST":
        #Save email & password entered by user to confirm account exists
        entered_email = request.form.get('email')
        entered_pass = request.form.get('password')
        #Check DB for email entered
        user_account = db.session.execute(db.select(User).where(User.email == entered_email))
        user = user_account.scalar()
        if user == None:
            #If the email is not in the DB, flashes the screen informing user
            error = 'Account does not exist'
            #return redirect(url_for("login", error=error))
        elif check_password_hash(user.password, entered_pass):
            login_user(user)
            return redirect(url_for('secrets'))
        else:
            #If the password is wrong, redirect to login with error message
            error = 'Password incorrect'
            #return redirect(url_for("login", error = error))
    return render_template("login.html", error = error)


@app.route('/secrets')
@login_required
def secrets():
    return render_template("secrets.html",name=current_user.name)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for("home"))


@app.route('/download')
@login_required
def download():
    return send_from_directory('static', 'files/cheat_sheet.pdf', as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
