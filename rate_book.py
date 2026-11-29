
import tkinter as tk
from tkinter import messagebox

from book_data import load_books, save_books


BG_COLOR = "#CAD2C5"
BUTTON_COLOR = "#84A98C"
HEADING_COLOR = "#354F52"
TEXT_COLOR = "#2F3E46"


def open_rate_book(parent):
    window = tk.Toplevel(parent)
    window.title("Rate Book")
    window.geometry("450x450")
    window.configure(bg=BG_COLOR)

    tk.Label(
        window,
        text="Rate a Book",
        font=("Arial", 24, "bold"),
        bg=BG_COLOR,
        fg=HEADING_COLOR
    ).pack(pady=20)

    books = load_books()

    # Ratings belong to books in the user's library, so provide
    # a clear message when there are no books to choose from.
    if not books:
        tk.Label(
            window,
            text="Add a book to your library first.",
            font=("Arial", 12),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=20)

        tk.Button(
            window,
            text="Back to Home",
            font=("Arial", 12),
            bg="#52796F",
            fg="white",
            command=window.destroy
        ).pack(pady=10)

        return window

    book_list = tk.Listbox(
        window,
        width=40,
        height=12,
        font=("Arial", 12),
        bg="white",
        fg=TEXT_COLOR
    )
    book_list.pack(pady=10)

    for book in books:
        book_list.insert(
            tk.END,
            f"{book['title']} - {book['author']}"
        )

    tk.Label(
        window,
        text="Choose a rating from 1 to 5",
        font=("Arial", 12),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(pady=5)

    # Start at 5 so the scale always has a valid rating selected.
    rating = tk.IntVar(value=5)

    tk.Scale(
        window,
        from_=1,
        to=5,
        orient="horizontal",
        variable=rating,
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        activebackground=BUTTON_COLOR
    ).pack()

    def save_rating():
        selection = book_list.curselection()

        # A rating needs a specific book to update.
        if not selection:
            messagebox.showwarning(
                "Select a Book",
                "Please select a book to rate.",
                parent=window
            )
            return

        index = selection[0]
        books[index]["rating"] = rating.get()

        # Save the updated list so the rating is still available
        # when the user opens BookMatch again.
        save_books(books)

        messagebox.showinfo(
            "Rating Saved",
            "Your rating was saved!",
            parent=window
        )

        window.destroy()

    tk.Button(
        window,
        text="Save Rating",
        command=save_rating,
        font=("Arial", 12),
        bg=BUTTON_COLOR,
        fg=TEXT_COLOR,
        width=20
    ).pack(pady=15)

    tk.Button(
        window,
        text="Back to Home",
        font=("Arial", 12),
        bg="#52796F",
        fg="white",
        command=window.destroy
    ).pack(pady=5)

    return window
