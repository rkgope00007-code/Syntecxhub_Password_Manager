import json
import random
import string
import pyperclip

from tkinter import *
from tkinter import messagebox

from cryptography.fernet import Fernet
from master_password import MASTER_PASSWORD

with open("key.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)


def generate_password():

    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!@#$%^&*"

    password = ""

    for i in range(6):
        password += random.choice(letters)

    for i in range(3):
        password += random.choice(numbers)

    for i in range(3):
        password += random.choice(symbols)

    password_list = list(password)

    random.shuffle(password_list)

    password = "".join(password_list)

    password_entry.delete(0, END)
    password_entry.insert(0, password)

    pyperclip.copy(password)


def save_password():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showerror(title="Error", message="Please fill all fields")
        return

    encrypted_password = fernet.encrypt(password.encode()).decode()

    new_data = {
        website: {
            "email": email,
            "password": encrypted_password
        }
    }

    try:
        with open("passwords.json", "r") as file:
            data = json.load(file)

    except:
        data = {}

    data.update(new_data)

    with open("passwords.json", "w") as file:
        json.dump(data, file, indent=4)

    website_entry.delete(0, END)
    password_entry.delete(0, END)

    messagebox.showinfo(title="Success", message="Password Saved!")

def search_password():

    website = website_entry.get()

    try:
        with open("passwords.json", "r") as file:
            data = json.load(file)

        if website in data:

            email = data[website]["email"]

            encrypted_password = data[website]["password"]

            decrypted_password = fernet.decrypt(
                encrypted_password.encode()
            ).decode()

            messagebox.showinfo(
                title=website,
                message=f"Email: {email}\nPassword: {decrypted_password}"
            )

        else:
            messagebox.showerror(title="Error", message="No data found")

    except:
        messagebox.showerror(title="Error", message="File not found")

def delete_password():

    website = website_entry.get()

    try:
        with open("passwords.json", "r") as file:
            data = json.load(file)

        if website in data:

            del data[website]

            with open("passwords.json", "w") as file:
                json.dump(data, file, indent=4)

            messagebox.showinfo(title="Deleted", message="Password deleted")

        else:
            messagebox.showerror(title="Error", message="Website not found")

    except:
        messagebox.showerror(title="Error", message="No file found")

def check_master_password():

    entered_password = master_password_entry.get()

    if entered_password == MASTER_PASSWORD:
        login_window.destroy()

    else:
        messagebox.showerror(title="Error", message="Wrong password")


login_window = Tk()

login_window.title("Login")

login_window.config(padx=40, pady=40)

master_password_label = Label(
    login_window,
    text="Enter Master Password"
)

master_password_label.pack()

master_password_entry = Entry(
    login_window,
    show="*"
)

master_password_entry.pack()

login_button = Button(
    login_window,
    text="Login",
    command=check_master_password
)

login_button.pack(pady=10)

login_window.mainloop()

window = Tk()

window.title("Secure Password Manager")

window.config(padx=40, pady=40)

# Labels

website_label = Label(text="Website")
website_label.grid(row=0, column=0)

email_label = Label(text="Email")
email_label.grid(row=1, column=0)

password_label = Label(text="Password")
password_label.grid(row=2, column=0)

# Entries

website_entry = Entry(width=35)
website_entry.grid(row=0, column=1)

email_entry = Entry(width=35)
email_entry.grid(row=1, column=1)

email_entry.insert(0, "example@gmail.com")

password_entry = Entry(width=21)
password_entry.grid(row=2, column=1)

# Buttons

search_button = Button(
    text="Search",
    width=13,
    command=search_password
)

search_button.grid(row=0, column=2)

generate_button = Button(
    text="Generate",
    command=generate_password
)

generate_button.grid(row=2, column=2)

save_button = Button(
    text="Save Password",
    width=17,
    command=save_password
)

save_button.grid(row=3, column=1)

delete_button = Button(
    text="Delete",
    width=14,
    command=delete_password
)

delete_button.grid(row=3, column=2)

window.mainloop()