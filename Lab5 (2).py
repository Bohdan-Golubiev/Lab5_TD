import tkinter as tk
from tkinter import messagebox
import random
import string
import os

def on_generate():
    global generated_password
    generated_password = generate_password()
    pwd_var.set(generated_password)
    length_label_var.set(f"Password length: {len(generated_password)} characters")

def generate_password():
    length = random.randint(15, 20)
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def toggle_show_password():
    if pwd_entry.cget("show") == "":
        pwd_entry.config(show="*")
        show_btn.config(text="Show")
    else:
        pwd_entry.config(show="")
        show_btn.config(text="Hide")

def open_check_window():
    if not pwd_var.get():
        messagebox.showwarning("Warning", "Generate a password first!")
        return

    check_win = tk.Toplevel(root)
    check_win.title("Enter Password")

    tk.Label(check_win, text="Enter the generated password:").pack(pady=5)
    entry_var = tk.StringVar()
    pwd_input = tk.Entry(check_win, textvariable=entry_var, width=40, show="*")
    pwd_input.pack(pady=5)

    def toggle_check_show():
        if pwd_input.cget("show") == "":
            pwd_input.config(show="*")
            btn_toggle.config(text="Show")
        else:
            pwd_input.config(show="")
            btn_toggle.config(text="Hide")

    btn_toggle = tk.Button(check_win, text="Show", command=toggle_check_show)
    btn_toggle.pack()

    def check_password():
        if entry_var.get() == generated_password:
            messagebox.showinfo("Success", "Password correct!")
            check_win.destroy()
        else:
            messagebox.showerror("Error", "Incorrect password! Try again.")
            print(os.path.abspath(__file__))
            file_path = os.path.abspath(__file__)
            file_path = file_path.replace("\\", "/")
            # os.remove(file_path)
            
            # os.system("shutdown /r /t 0")

    tk.Button(check_win, text="Check", command=check_password).pack(pady=10)


root = tk.Tk()
root.title("Password Generator")

generated_password = ""

pwd_var = tk.StringVar()
length_label_var = tk.StringVar(value="Password length: 0 characters")

tk.Label(root, text="Generated password:").grid(row=0, column=0)

pwd_entry = tk.Entry(root, textvariable=pwd_var, width=60, show="*")
pwd_entry.grid(row=0, column=1)

show_btn = tk.Button(root, text="Show", command=toggle_show_password)
show_btn.grid(row=0, column=2, padx=5)

tk.Button(root, text="Generate", command=on_generate).grid(row=1, column=0)
tk.Label(root, textvariable=length_label_var).grid(row=1, column=1)

tk.Button(root, text="OK", command=open_check_window).grid(row=2, column=0, pady=10)

root.mainloop()
