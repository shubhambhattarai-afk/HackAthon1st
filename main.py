
import customtkinter as ctk
import json
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Login Form")
app.geometry("400x500")
app.resizable(False, False)

# JSON file
FILE = "users.json"


def load_users():
    if not os.path.exists(FILE):
        return {}

    try:
        with open(FILE, "r") as f:
            data = json.load(f)

            if isinstance(data, dict):
                return data
            return {}

    except (json.JSONDecodeError, OSError):
        return {}


# Save user data
def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f, indent=4)


# Main frame
frame = ctk.CTkFrame(
    app,
    width=300,
    height=380,
    corner_radius=15
)
frame.pack(pady=60, padx=40, fill="both", expand=True)


# Title
title = ctk.CTkLabel(
    frame,
    text="Welcome!",
    font=("Arial", 26, "bold")
)
title.pack(pady=(35, 25))


# Username
username = ctk.CTkEntry(
    frame,
    placeholder_text="Username",
    width=250,
    height=40
)
username.pack(pady=12)


# Password
password = ctk.CTkEntry(
    frame,
    placeholder_text="Password",
    show="*",
    width=250,
    height=40
)
password.pack(pady=12)


# Result message
result = ctk.CTkLabel(
    frame,
    text="",
    font=("Arial", 13)
)
result.pack(pady=5)


# Login function
def login():
    user = username.get().strip()
    pwd = password.get()

    users = load_users()

    if user in users and users[user] == pwd:
        result.configure(
            text="Login Successful!",
            text_color="green"
        )
        app.after(2000, app.destroy)

    else:
        result.configure(
            text="Invalid Username or Password!",
            text_color="red"
        )


# Signup function
def signup():
    user = username.get().strip()
    pwd = password.get()

    if not user or not pwd:
        result.configure(
            text="Please fill all fields!",
            text_color="red"
        )
        return

    users = load_users()

    if user in users:
        result.configure(
            text="Username already exists!",
            text_color="red"
        )
        return

    users[user] = pwd
    save_users(users)

    result.configure(
        text="Signup Successful! Now Login.",
        text_color="green"
    )

    username.delete(0, "end")
    password.delete(0, "end")


# Login button
login_btn = ctk.CTkButton(
    frame,
    text="LOGIN",
    width=250,
    height=40,
    corner_radius=10,
    command=login
)
login_btn.pack(pady=(15, 10))


# Signup button
signup_btn = ctk.CTkButton(
    frame,
    text="SIGN UP",
    width=250,
    height=40,
    corner_radius=10,
    command=signup
)
signup_btn.pack(pady=10)


app.mainloop()
