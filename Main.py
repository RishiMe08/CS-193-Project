
import tkinter as tk
from tkinter import font

from login import open_login
from user_data import user_has_completed_survey
from survey import open_survey

from library import open_library
from add_book import open_add_book
from rate_book import open_rate_book
from search_book import open_search_books
from recommendations import open_recommendations


BG_COLOR = "#CAD2C5"
BUTTON_COLOR = "#84A98C"
SECONDARY_COLOR = "#52796F"
HEADING_COLOR = "#354F52"
TEXT_COLOR = "#2F3E46"
CARD_COLOR = "#E8EDE4"

BODY_FONT = "Oswald"
HEADING_FONT = "Edu NSW ACT Cursive"


def create_button(parent, text, command):
    # Use one shared button style so the home page stays visually consistent.
    button = tk.Button(
        parent,
        text=text,
        font=(BODY_FONT, 14),
        bg=BUTTON_COLOR,
        fg=HEADING_COLOR,
        activebackground=SECONDARY_COLOR,
        activeforeground="white",
        width=24,
        height=1,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=command
    )
    button.pack(pady=6)


def show_home():
    # Rebuild the main page after login instead of keeping
    # login or survey widgets visible.
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg=BG_COLOR)

    home_frame = tk.Frame(root, bg=BG_COLOR)
    home_frame.pack(fill="both", expand=True, padx=25, pady=20)

    heading = tk.Label(
        home_frame,
        text="BookMatch",
        font=(HEADING_FONT, 36),
        bg=BG_COLOR,
        fg=HEADING_COLOR
    )
    heading.pack(pady=(15, 0))

    subtitle = tk.Label(
        home_frame,
        text="Find your next favorite book",
        font=(BODY_FONT, 16),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    subtitle.pack(pady=(0, 20))

    card = tk.Frame(
        home_frame,
        bg=CARD_COLOR,
        padx=25,
        pady=20
    )
    card.pack(fill="both", expand=True)

    # Each button opens a separate feature window so the home page
    # remains the central place to access the app's features.
    create_button(
        card,
        "View Library",
        lambda: open_library(root)
    )

    create_button(
        card,
        "Add Book",
        lambda: open_add_book(root)
    )

    create_button(
        card,
        "Rate Book",
        lambda: open_rate_book(root)
    )

    create_button(
        card,
        "Search Books",
        lambda: open_search_books(root)
    )

    create_button(
        card,
        "Get Recommendations",
        lambda: open_recommendations(root)
    )

    footer = tk.Label(
        home_frame,
        text="A little more reading, a little more discovery",
        font=(BODY_FONT, 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    footer.pack(pady=(15, 5))


def after_login():
    # Returning users can go straight to the home page,
    # while new users complete the survey before continuing.
    if user_has_completed_survey():
        show_home()
    else:
        open_survey(
            root,
            on_complete=show_home,
            required=True
        )


root = tk.Tk()
root.title("BookMatch")
root.geometry("600x650")
root.configure(bg=BG_COLOR)

# Set shared defaults so widgets across different pages use
# the same body font without repeating it everywhere.
root.option_add("*Font", "Oswald 13")
root.option_add("*Button.Font", "Oswald 14")
root.option_add("*Label.Font", "Oswald 13")
root.option_add("*Entry.Font", "Oswald 13")

open_login(root, after_login)

root.mainloop()
