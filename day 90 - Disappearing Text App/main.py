#Application that erases all text if the user has not typed anything in the last 10 seconds
from tkinter import *

THEME_COLOR = "#375362"

def reset_window():
    global countdownTimer, timer_label
    countdownTimer = 10

    text_box = Text(window, width=175, height=65, bg="white", highlightthickness=0)
    text_box.grid(column=0,row=1, columnspan=3, pady= 20)
    text_box.focus_set()

    timer_label = Label(text=f"{countdownTimer} seconds before wipe", fg="white", bg=THEME_COLOR, font=('Arial', 24, 'bold'))
    timer_label.grid(row=0,column=1)

    if countdownTimer >= 1:
        window.bind('<Key>', key_press)
        window.after(1000, update_timer)

#Function to countdown the timer if no keys are pressed, at 0 seconds resets the window
def update_timer():
    global countdownTimer
    countdownTimer -= 1
    timer_label.configure(text=f"{countdownTimer} seconds before wipe", fg="white", bg=THEME_COLOR, font=('Arial', 24, 'bold'))
    if countdownTimer == 0:
        reset_window()
    else:
        window.after(1000, update_timer)

#Function to reset the timer on any keypress
def key_press(event=None):
    global countdownTimer
    if event.char:
        countdownTimer = 11

window = Tk()
window.title("Dissappearing Text")
window.config(width=200, height=80, padx=20, pady=20, bg=THEME_COLOR)

reset_window()
window.mainloop()