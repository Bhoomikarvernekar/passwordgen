import tkinter as tk
from tkinter import messagebox
import random
import string

# -----------------------------
# Strong Password Generator
# -----------------------------

SYMBOLS = "!@#$%^&*()-_=+[]{}<>?/"

def generate_password():
    username = entry_username.get().strip()

    if not username:
        messagebox.showwarning("Input Required", "Please enter your username.")
        return

    # Remove spaces from username
    username = username.replace(" ", "")

    # Randomly capitalize some letters from username
    username_part = "".join(
        c.upper() if random.choice([True, False]) else c.lower()
        for c in username[:4]
    )

    # Ensure password contains:
    # - Uppercase
    # - Lowercase
    # - Digits
    # - Symbols
    password_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(SYMBOLS)
    ]

    # Add remaining random characters
    all_chars = string.ascii_letters + string.digits + SYMBOLS
    while len(password_chars) < 12:
        password_chars.append(random.choice(all_chars))

    random.shuffle(password_chars)

    # Mix username with random characters
    password = username_part + "".join(password_chars)

    # Shuffle again for better randomness
    password = list(password)
    random.shuffle(password)
    password = "".join(password)

    password_var.set(password)


def copy_password():
    password = password_var.get()

    if not password:
        messagebox.showinfo("No Password", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo("Copied", "Password copied to clipboard!")


# -----------------------------
# GUI
# -----------------------------

root = tk.Tk()
root.title("Strong Password Generator")
root.geometry("500x280")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Strong Password Generator",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(
    frame,
    text="Username:",
    font=("Arial", 11)
).grid(row=0, column=0, padx=5, pady=5)

entry_username = tk.Entry(frame, width=30, font=("Arial", 11))
entry_username.grid(row=0, column=1, padx=5)

tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 11),
    width=22,
    command=generate_password
).pack(pady=15)

password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    width=40,
    font=("Consolas", 12),
    justify="center"
)
password_entry.pack(pady=5)

tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 11),
    width=22,
    command=copy_password
).pack(pady=10)

root.mainloop()