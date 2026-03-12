from tkinter import *
import random
import pandas

BACKGROUND_COLOR = "#B1DDC6"
foreign_word_bg = "./100 days of code - Public/day 31 - Flash Cards/images/card_front.png"
english_word_bg = "./100 days of code - Public/day 31 - Flash Cards/images/card_back.png"
wrong_image_path = "./100 days of code - Public/day 31 - Flash Cards/images/wrong.png"
correct_image_path = "./100 days of code - Public/day 31 - Flash Cards/images/right.png"
french_data_path = "./100 days of code - Public/day 31 - Flash Cards/data/french_words.csv"
words_to_learn_path = "./100 days of code - Public/day 31 - Flash Cards/data/words_to_learn.csv"
current_word = {}
#===========================================#Button Click#===========================================#
def button_click():
    global current_word, flip_timer
    window.after_cancel(flip_timer)
    current_word = random.choice(org_data)
    canvas.itemconfig(canvas_language, text="French",fill="black")
    canvas.itemconfig(canvas_word, text=current_word["French"],fill="black")
    canvas.itemconfig(canvas_image, image=front_image)
    flip_timer = window.after(3000, flip_card)
#===========================================#Known Button Click#===========================================#
def is_known():
    org_data.remove(current_word)
    words_to_learn = pandas.DataFrame(org_data)
    words_to_learn.to_csv(words_to_learn_path, index=False)
    button_click()

#=====================================#Generating A Random Word#=====================================#
def flip_card():
    canvas.itemconfig(canvas_image, image=back_image)
    canvas.itemconfig(canvas_language, text="English", fill="white")
    canvas.itemconfig(canvas_word, text=current_word["English"], fill="white")
#==========================================#Grabbing Data#===========================================#
try:
    data = pandas.read_csv(words_to_learn_path)
except FileNotFoundError:
    data = pandas.read_csv(french_data_path)
    org_data = data.to_dict(orient="records")
else:
    org_data = data.to_dict(orient="records")
#=============================================#UI Setup#=============================================#
window = Tk()
window.title("Flash Cards")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, flip_card)

canvas = Canvas(width=800,height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
front_image = PhotoImage(file=foreign_word_bg)
back_image = PhotoImage(file=english_word_bg)
canvas_image = canvas.create_image(400,263,image=front_image)
canvas_language = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
canvas_word = canvas.create_text(400, 263, text="Word", font=("Ariel", 60, "bold"))
canvas.grid(column=0,row=0, columnspan=2)

wrong_image = PhotoImage(file=wrong_image_path)
wrong_button = Button(width=100, height=100, image=wrong_image, highlightthickness=0, command=button_click)
wrong_button.grid(column=0,row=1)

correct_image = PhotoImage(file=correct_image_path)
correct_button = Button(width=100, height=100, image=correct_image, highlightthickness=0, command=is_known)
correct_button.grid(column=1,row=1)

button_click()
window.mainloop()
