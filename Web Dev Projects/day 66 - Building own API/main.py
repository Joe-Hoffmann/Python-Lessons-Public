from flask import Flask, jsonify, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, func

'''
Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)

# CREATE DB
class Base(DeclarativeBase):
    pass
# Connect to Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# Cafe TABLE Configuration
class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")

# HTTP GET - Read Record

@app.route("/random", methods=['GET'])
def random(): 
    random_cafe = db.session.scalars(db.select(Cafe).order_by(func.random())).first()
    return jsonify(cafe={
        "id": random_cafe.id,
        "name": random_cafe.name,
        "map_url": random_cafe.map_url,
        "img_url": random_cafe.img_url,
        "location": random_cafe.location,
        "seats": random_cafe.seats,            
        "has_toilet": random_cafe.has_toilet,
        "has_wifi": random_cafe.has_wifi,
        "has_sockets": random_cafe.has_sockets,
        "can_take_calls": random_cafe.can_take_calls,
        "coffee_price": random_cafe.coffee_price,
    })

@app.route("/all", methods=['GET'])
def all(): 
    result = db.session.execute(db.select(Cafe).order_by(Cafe.name))
    all_cafes = result.scalars().all()
    cafe_list = []
    for cafes in all_cafes:
        cafe_data = {
        "id": cafes.id,
        "name": cafes.name,
        "map_url": cafes.map_url,
        "img_url": cafes.img_url,
        "location": cafes.location,
        "seats": cafes.seats,            
        "has_toilet": cafes.has_toilet,
        "has_wifi": cafes.has_wifi,
        "has_sockets": cafes.has_sockets,
        "can_take_calls": cafes.can_take_calls,
        "coffee_price": cafes.coffee_price,
        }
        cafe_list.append(cafe_data)
    return jsonify(cafes=cafe_list)

@app.route("/search/<string:location>", methods=['GET'])
def search(location): 
    result = db.session.execute(db.select(Cafe).where(Cafe.location == location))
    found_cafes = result.scalars().all()
    cafe_list = []
    if found_cafes != []:
        for cafes in found_cafes:
            cafe_data = {
            "id": cafes.id,
            "name": cafes.name,
            "map_url": cafes.map_url,
            "img_url": cafes.img_url,
            "location": cafes.location,
            "seats": cafes.seats,            
            "has_toilet": cafes.has_toilet,
            "has_wifi": cafes.has_wifi,
            "has_sockets": cafes.has_sockets,
            "can_take_calls": cafes.can_take_calls,
            "coffee_price": cafes.coffee_price,
            }
            cafe_list.append(cafe_data)
        return jsonify(cafes=cafe_list)
    else:
        no_found = {}
        no_found["Not Found"] = "Sorry, we don't have a cafe at that location."
        return jsonify(error=no_found)
# HTTP POST - Create Record
@app.route("/add", methods=['POST'])
def add():
    new_cafe = Cafe(name=request.form.get("name"),
        map_url=request.form.get("map_url"),
        img_url=request.form.get("img_url"),
        location=request.form.get("location"),
        has_sockets=bool(request.form.get("has_sockets")),
        has_toilet=bool(request.form.get("has_toilet")),
        has_wifi=bool(request.form.get("has_wifi")),
        can_take_calls=bool(request.form.get("can_take_calls")),
        seats=request.form.get("seats"),
        coffee_price=request.form.get("coffee_price")
    )
    db.session.add(new_cafe)
    db.session.commit()
    return jsonify(response = {'Success': 'Cafe added successfully'})
# HTTP PUT/PATCH - Update Record
@app.route("/update-price/<int:cafe_id>", methods=['PATCH'])
def update_price(cafe_id):
    new_price = request.args.get("new_price")
    cafe = db.session.get(Cafe, cafe_id)
    if cafe:
        cafe.coffee_price = new_price
        db.session.commit()
        return jsonify(response = {'Success': 'Cafe coffee price updated successfully'}), 200
    else:
        return jsonify(error = {'Not Found': 'Sorry a cafe with that id was not found in the database'}), 404

# HTTP DELETE - Delete Record
@app.route("/report-closed/<int:cafe_id>", methods=['DELETE'])
def report_closed(cafe_id):
    check_api = request.args.get("api-key")
    delete_cafe = db.session.get(Cafe, cafe_id)
    if check_api == "TopSecretAPIKey":
        if delete_cafe != None:
            db.session.delete(delete_cafe)
            db.session.commit()
            return jsonify(response = {'Success': 'Cafe removed successfully'}), 200
        else:
            return jsonify(error = {'Not Found': 'Sorry a cafe with that id was not found in the database'}), 404
    else:
        return {'error':"Sorry, that's not allowed. Make sure you have the correct api_key."}, 403

if __name__ == '__main__':
    app.run(debug=True)
