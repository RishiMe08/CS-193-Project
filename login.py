
import tkinter as tk
from tkinter import messagebox

from user_data import create_account, login_user


BG_COLOR = "#CAD2C5"
BUTTON_COLOR = "#84A98C"
SECONDARY_COLOR = "#52796F"
HEADING_COLOR = "#354F52"
TEXT_COLOR = "#2F3E46"
CARD_COLOR = "#E8EDE4"
ENTRY_COLOR = "#F7F8F5"

HEADING_FONT = "Edu NSW ACT Cursive"
BODY_FONT = "Oswald"


def open_login(parent, on_login):
    # Replace the current page so login is displayed without
    # leaving old widgets from a previous screen behind.
    for widget in parent.winfo_children():
        widget.destroy()

    parent.configure(bg=BG_COLOR)

    login_frame = tk.Frame(parent, bg=BG_COLOR)
    login_frame.pack(fill="both", expand=True)

    heading = tk.Label(
        login_frame,
        text="BookMatch",
        font=(HEADING_FONT, 36),
        bg=BG_COLOR,
        fg=HEADING_COLOR
    )
    heading.pack(pady=(35, 0))

    subtitle = tk.Label(
        login_frame,
        text="Your next favorite book is waiting!",
        font=(BODY_FONT, 15),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    subtitle.pack(pady=(0, 20))

    card = tk.Frame(
        login_frame,
        bg=CARD_COLOR,
        padx=30,
        pady=25
    )
    card.pack(padx=35, fill="x")

    page_title = tk.Label(
        card,
        text="Welcome Back",
        font=(HEADING_FONT, 25),
        bg=CARD_COLOR,
        fg=HEADING_COLOR
    )
    page_title.pack(pady=(0, 15))

    username_label = tk.Label(
        card,
        text="Username",
        font=(BODY_FONT, 14),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )
    username_label.pack(anchor="w")

    username_entry = tk.Entry(
        card,
        font=(BODY_FONT, 14),
        bg=ENTRY_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        bd=0
    )
    username_entry.pack(fill="x", ipady=7, pady=(3, 12))

    password_label = tk.Label(
        card,
        text="Password",
        font=(BODY_FONT, 14),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )
    password_label.pack(anchor="w")

    password_entry = tk.Entry(
        card,
        font=(BODY_FONT, 14),
        bg=ENTRY_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        bd=0,
        show="*"
    )
    password_entry.pack(fill="x", ipady=7, pady=(3, 12))

    # These fields are only shown during registration, keeping
    # the normal login screen simpler.
    confirm_label = tk.Label(
        card,
        text="Confirm Password",
        font=(BODY_FONT, 14),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )

    confirm_entry = tk.Entry(
        card,
        font=(BODY_FONT, 14),
        bg=ENTRY_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        bd=0,
        show="*"
    )

    def login():
        username = username_entry.get().strip()
        password = password_entry.get()

        # Avoid sending incomplete credentials to the account system.
        if not username or not password:
            messagebox.showerror(
                "Missing Information",
                "Please enter your username and password."
            )
            return

        success, message = login_user(username, password)

        if success:
            on_login()
        else:
            messagebox.showerror("Login Failed", message)

    def register():
        username = username_entry.get().strip()
        password = password_entry.get()
        confirm_password = confirm_entry.get()

        if not username or not password or not confirm_password:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        # Require a minimum password length before creating an account.
        if len(password) < 8:
            messagebox.showerror(
                "Password Too Short",
                "Your password must be at least 8 characters long."
            )
            return

        # Confirmation helps catch typing mistakes before saving credentials.
        if password != confirm_password:
            messagebox.showerror(
                "Passwords Do Not Match",
                "Please make sure both passwords match."
            )
            return

        success, message = create_account(username, password)

        if success:
            messagebox.showinfo(
                "Account Created",
                "Your account has been created!"
            )

            # Log in the new account so the user can continue
            # into the app without entering their credentials again.
            login_user(username, password)
            on_login()
        else:
            messagebox.showerror("Registration Failed", message)

    def show_login():
        # Hide registration-only fields when switching back to login.
        confirm_label.pack_forget()
        confirm_entry.pack_forget()

        page_title.config(text="Welcome Back")
        action_button.config(text="Log In", command=login)
        switch_button.config(
            text="New to BookMatch? Create an account",
            command=show_register
        )

    def show_register():
        # Add password confirmation only when creating an account.
        confirm_label.pack(anchor="w")
        confirm_entry.pack(fill="x", ipady=7, pady=(3, 12))

        page_title.config(text="Create an Account")
        action_button.config(text="Create Account", command=register)
        switch_button.config(
            text="Already have an account? Log in",
            command=show_login
        )

    action_button = tk.Button(
        card,
        text="Log In",
        font=(BODY_FONT, 15),
        bg=BUTTON_COLOR,
        fg=HEADING_COLOR,
        activebackground=SECONDARY_COLOR,
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        command=login
    )
    action_button.pack(fill="x", ipady=7, pady=(10, 8))

    switch_button = tk.Button(
        card,
        text="New to BookMatch? Create an account",
        font=(BODY_FONT, 12),
        bg=CARD_COLOR,
        fg=SECONDARY_COLOR,
        activebackground=CARD_COLOR,
        activeforeground=HEADING_COLOR,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=show_register
    )
    switch_button.pack(pady=(5, 0))

    footer = tk.Label(
        login_frame,
        text="Read more. Discover more.",
        font=(BODY_FONT, 12),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    footer.pack(pady=20)

    # Put the cursor in the username field when the page opens.
    username_entry.focus_set()
