from tkinter import *
import tkinter
from data import data

def start_test():
    global passedSeconds, writeAble, current_quote, quote_list, amountWords, timeleftLabel
    quote_list = []
    current_quote = 0
    amountWords = 0
    for quote in data:
        quote_to_type = quote['quote']
        quote_list.append(quote_to_type)
    passedSeconds = 0
    timeleftLabel = Label(window, text=f'0 Seconds', fg='grey')
    timeleftLabel.place(relx=0.5, rely=0.4, anchor=S)
    if passedSeconds < 60:
        set_current_quote(quote_list,current_quote)
        writeAble = True
        window.bind('<Key>', keyPress)
        window.after(60000, stopTest)
        window.after(1000, addSecond)

def set_current_quote(quote_list, current_quote):
    global labelLeft, labelRight, currentLetterLabel
    split = 0

    labelLeft = Label(window, text=quote_list[current_quote][0:split], fg='grey')
    labelLeft.place(relx=0.5, rely=0.5, anchor=E)

    labelRight = Label(window, text=quote_list[current_quote][split:])
    labelRight.place(relx=0.5, rely=0.5, anchor=W)

    currentLetterLabel = Label(window, text=quote_list[current_quote][split], fg='grey')
    currentLetterLabel.place(relx=0.5, rely=0.6, anchor=N)

def stopTest():
    global writeAble, amountWords
    writeAble = False
    # Calculating the amount of words

    # Destroy all unwanted widgets.
    timeleftLabel.destroy()
    currentLetterLabel.destroy()
    labelRight.destroy()
    labelLeft.destroy()

    global ResultLabel
    ResultLabel = Label(window, text=f'Words per Minute: {amountWords}', fg='black')
    ResultLabel.place(relx=0.5, rely=0.4, anchor=CENTER)

    # Display a button to restart the game
    global ResultButton
    ResultButton = Button(window, text=f'Retry', command=restart)
    ResultButton.place(relx=0.5, rely=0.6, anchor=CENTER)

def restart():
    # Destry result widgets
    ResultLabel.destroy()
    ResultButton.destroy()

    # re-setup writing labels.
    start_test()

def addSecond():
    # Add a second to the counter.

    global passedSeconds
    passedSeconds += 1
    timeleftLabel.configure(text=f'{passedSeconds} Seconds')

    # call this function again after one second if the time is not over.
    if writeAble:
        window.after(1000, addSecond)

def keyPress(event=None):
    try:
        if event.char.lower() == labelRight.cget('text')[0].lower():
            # Deleting one from the right side.
            labelRight.configure(text=labelRight.cget('text')[1:])
            # Deleting one from the right side.
            labelLeft.configure(text=labelLeft.cget('text') + event.char.lower())
            #set the next Letter Label
            currentLetterLabel.configure(text=labelRight.cget('text')[0])
    except tkinter.TclError:
        pass
    except IndexError:
        global current_quote, quote_list, amountWords
        amountWords += len(labelLeft.cget('text').split(' '))
        current_quote +=1
        labelLeft.configure(text="")
        set_current_quote(quote_list, current_quote)

window = Tk()
window.title("Type Speed Test")
window.geometry("800x300")
window.config(padx=100,pady=50)

start_test()
window.mainloop()