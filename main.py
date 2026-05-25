from tkinter import *
import random
import string

# ---------------- GENERATE PASSWORD ---------------- #

def generate_password():

    length = length_entry.get()

    if length == "":
        password_var.set("Enter Length")
        return

    length = int(length)

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for i in range(length):
        password += random.choice(characters)

    password_var.set(password)


# ---------------- COPY PASSWORD ---------------- #

def copy_password():

    password = password_var.get()

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()


# ---------------- MAIN WINDOW ---------------- #

root = Tk()

root.title("Password Generator")
root.geometry("700x350")
root.config(bg="#ffffff")

# ---------------- TITLE ---------------- #

title = Label(
    root,
    text="Password Generator",
    font=("Arial", 24, "bold"),
    bg="white",
    fg="#222222"
)

title.pack(pady=20)

# ---------------- INPUT FRAME ---------------- #

input_frame = Frame(root, bg="white")
input_frame.pack(pady=10)

length_label = Label(
    input_frame,
    text="How Many Characters:",
    font=("Arial", 14),
    bg="white",
    fg="#444444"
)

length_label.grid(row=0, column=0, padx=10)

length_entry = Entry(
    input_frame,
    font=("Arial", 16),
    width=10,
    bd=2,
    relief=SOLID,
    justify="center"
)

length_entry.grid(row=0, column=1)

# ---------------- PASSWORD DISPLAY ---------------- #

password_var = StringVar()

password_box = Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 18),
    width=35,
    justify="center",
    bd=3,
    relief=SOLID,
    fg="#000000",
    bg="#f5f5f5"
)

password_box.pack(pady=40)

# ---------------- BUTTON FRAME ---------------- #

button_frame = Frame(root, bg="white")
button_frame.pack()

# Generate Button
generate_btn = Button(
    button_frame,
    text="Generate Strong Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    padx=20,
    pady=10,
    bd=0,
    cursor="hand2"
)

generate_btn.grid(row=0, column=0, padx=15)

# Copy Button
copy_btn = Button(
    button_frame,
    text="Copy to Clipboard",
    command=copy_password,
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    activebackground="#1976D2",
    padx=20,
    pady=10,
    bd=0,
    cursor="hand2"
)

copy_btn.grid(row=0, column=1, padx=15)

# ---------------- RUN WINDOW ---------------- #

root.mainloop()