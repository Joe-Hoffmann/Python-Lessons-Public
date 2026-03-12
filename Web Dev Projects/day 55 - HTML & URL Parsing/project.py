from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1 style="text-align: center">Guess a number between 0 and 9</h1> \
            <img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExMzB3ZHlveTg4a2lmODBlcTZlcnljNzUyMTZ5eWs1NHU3bXoxNnE3biZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/HQRgg6ks7nkyY/giphy.gif" align="center">'

answer = random.randint(0,9)

@app.route("/<int:guess>")
def check_guess(guess):
    if guess == answer:
        return f'<h1 style="text-align: center">You got the answer {answer}!</h1> \
                <img src="https://media.giphy.com/media/3oEduKVQdG4c0JVPSo/giphy.gif?cid=790b7611selwz32k39450rm3fseh3eoeh7xrhfoq6zi8x1ds&ep=v1_gifs_search&rid=giphy.gif&ct=g">'
    elif guess < answer:
        return '<h1 style="text-align: center">Too Low</h1> \
                <img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcXY4YmoyeWUyMmRmODdwd3BvbzJ6NjNiMms4Nmd0OWY2N3QzMWZ0OSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3oKHWfu68Q6XOz2I6Y/giphy.gif">'
    else:
        return '<h1 style="text-align: center">Too Low</h1> \
                <img src="https://media.giphy.com/media/3og0IuWMpDm2PdTL8s/giphy.gif?cid=790b7611p0tzx48iurn3e2cwxxvh5bqdz393duy6zel0zcw5&ep=v1_gifs_search&rid=giphy.gif&ct=g">'

if __name__ == "__main__":
    app.run(debug=True)