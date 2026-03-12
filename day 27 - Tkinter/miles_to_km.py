from tkinter import *

FONT = ("Arial", 24, "bold")

window = Tk()
window.title("Mile to KM Converter")
window.config(padx=20,pady=20)

miles_label = Label(text="Miles", font= FONT)
miles_label.grid(column=3,row=1)
equals_label = Label(text="is equal to", font= FONT)
equals_label.grid(column=1,row=2)
km_label = Label(text="KM", font= FONT)
km_label.grid(column=3,row=2)
answer_label = Label(text="", font= FONT)
answer_label.grid(column=2,row=2)

def calculate():
    entered = int(input.get())
    converted = entered * 1.609344
    answer_label["text"] = round(converted)

button = Button(text="Calculate", command=calculate)
button.grid(column=2,row=3)

input = Entry()
input.config(width=8)
input.focus()
input.grid(column=2,row=1)

window.mainloop()