from tkinter import *
import math

tomato_location = "./100 days of code - Public/day 28 - Pomodoro GUI/tomato.png"
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 1
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 20
REPS = 0
TIMER = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    window.after_cancel(TIMER)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="Timer", fg=GREEN)
    check_label.config(text="")
    global REPS
    REPS = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global REPS
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    if REPS % 2 == 0:
        timer_label.config(text="Work", fg=GREEN)
        count_down(work_sec)
        REPS += 1
    elif REPS / 7 == 1:
        timer_label.config(text="Long Break", fg=RED)
        count_down(long_break_sec)
        REPS = 0
    else:
        timer_label.config(text="Short Break", fg=PINK)
        count_down(short_break_sec)
        REPS += 1

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    minutes = math.floor(count / 60)
    seconds = count % 60
    if seconds < 10:
        seconds = f"0{seconds}"
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count > 0:
        global TIMER
        TIMER = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(REPS/2)
        for r in range(work_sessions):
            marks += check
            check_label["text"] = marks

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)

canvas = Canvas(width=200,height=224,bg=YELLOW, highlightthickness=0)
image = PhotoImage(file=tomato_location)
canvas.create_image(100,112,image=image)
timer_text = canvas.create_text(100,130, text="00:00", fill="White", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1,row=1)

timer_label = Label(text="Timer", font=(FONT_NAME, 36, "bold"), bg=YELLOW, fg=GREEN)
timer_label.grid(column=1,row=0)

start_button = Button(text="Start", command=start_timer)
start_button.grid(column=0,row=2)

reset_button = Button(text="Reset", command=reset_timer)
reset_button.grid(column=2,row=2)

check = "✔"
check_label = Label(text="", font=(FONT_NAME, 15, "bold"), bg=YELLOW, fg=GREEN)
check_label.grid(column=1, row=3)

window.mainloop()