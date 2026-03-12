from tkinter import *
from tkinter import messagebox
import pyperclip
import random
import json

logo_location = "./100 days of code - Public/day 30 - Errors Exceptions & JSON/Pass manager exercise/logo.png"
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

def random_pass_clicked():
    pass_input.delete(0, END)

    get_letters = random.choices(letters, k=8)
    get_numbers = random.choices(numbers, k=6)
    get_symbols = random.choices(symbols, k=6)

    total_pass = get_symbols + get_letters + get_numbers
    random.shuffle(total_pass)

    password = "".join(total_pass)
    
    pass_input.insert(0, password)

    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_pass_clicked():
    website = web_input.get()
    email = email_input.get()
    password = pass_input.get()

    if len(website) == 0:
        messagebox.showerror(title="Missing data", message="You are missing data in the Website field")
    elif len(email) == 0:
        messagebox.showerror(title="Missing data", message="You are missing data in the Email/Username field")
    elif len(password) == 0:
        messagebox.showerror(title="Missing data", message="You are missing data in the Password field")

    new_data = {
        website: {
            "email":email,
            "password":password
        }
    }
    save_path = "./100 days of code - Public/day 30 - Errors Exceptions & JSON/Pass manager exercise/data.json"
    try:
        with open(save_path, "r") as file:
            # Reading old data
            data = json.load(file)
    except FileNotFoundError:
        with open(save_path,"w") as file:
            json.dump(new_data,file,indent=4)

    else:
        # Updating old data with new data
        data.update(new_data)
        with open(save_path,"w") as file:
            #Saving the updated data
            json.dump(data,file, indent=4)
    finally:
        web_input.delete(0, END)
        pass_input.delete(0, END)
# ---------------------------- SEARCH ------------------------------- #

def search_clicked():
    file_path = "./100 days of code - Public/day 30 - Errors Exceptions & JSON/Pass manager exercise/data.json"
    website = web_input.get()
    try:
        with open(file_path, "r") as file:
            # Reading old data
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="No Data File Found")
    else:
        if website in data:
            messagebox.showinfo(title=f"{website}",message=f"Email: {data[website]["email"]}\nPassword: {data[website]["password"]}")
        else:
            messagebox.showwarning(title="Not Found", message=f"Website {website} not found.")
    finally:
        web_input.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)

canvas = Canvas(width=200,height=200)
image = PhotoImage(file=logo_location)
canvas.create_image(100,100,image=image)
canvas.grid(column=1,row=0)

web_label = Label(text="Website: ", font=("Arial", 12, "bold"))
web_label.grid(column=0,row=1)

email_label = Label(text="Email/Username: ", font=("Arial", 12, "bold"))
email_label.grid(column=0,row=2)

pass_label = Label(text="Password: ", font=("Arial", 12, "bold"))
pass_label.grid(column=0,row=3)

web_input = Entry(width=34)
web_input.grid(column=1,row=1)
web_input.focus()

email_input = Entry(width=53)
email_input.grid(column=1,row=2, columnspan=2)

pass_input = Entry(width=34)
pass_input.grid(column=1,row=3)

gen_pass_button = Button(text="Generate Password", command=random_pass_clicked)
gen_pass_button.grid(column=2,row=3)

add_pass_button = Button(text="Add", width=45, command=add_pass_clicked)
add_pass_button.grid(column=1,row=4, columnspan=2)

search_button = Button(text="Search", width=15, command=search_clicked)
search_button.grid(column=2,row=1)

window.mainloop()