from tkinter import *

# Discussed placement of widgets, 3 options, Pack, Place, and Grid
#Pack is hard to put items into specific spots
#Place uses x/y coords, issue is need to get the specific points
#Grid uses columns and rows, easier placement than Place but more specific than Pack

# Creating the window
window = Tk()
window.title("My First GUI Program") # Setting a title
window.minsize(width=500, height=300) # Setting the window size
window.config(padx=20,pady=20) # Adds a space around the top, bottom, and sides

# Creating the label in the window
my_Label = Label(text="I am a Label", font=("Arial", 24, "bold"))
#my_Label.pack() 
my_Label.grid(column=0,row=0)

#
my_Label["text"] = "New Text"
my_Label.config(text="New Text")

def button_clicked():
    my_Label["text"] = input.get()

# Creating a button inside the window
button = Button(text="Click Me", command=button_clicked)
button.grid(column=1,row=1)

# Creating a text box that the user can type in
input = Entry()
input.grid(column=3,row=2)

button2 = Button(text="New Button")
button2.grid(column=2,row=0)

window.mainloop()