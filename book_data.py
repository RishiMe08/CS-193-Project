
import json

from user_data import get_books_file


def load_books():
    file_path = get_books_file()

    # Create an empty library for a new user so the rest of the app
    # can always expect a books file to exist.
    if not file_path.exists():
        save_books([])
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    # A damaged or inaccessible file should not crash the app while
    # opening the library. Returning an empty list lets the app continue.
    except (json.JSONDecodeError, OSError):
        return []


def save_books(books):
    file_path = get_books_file()

    # JSON keeps the user's library in a simple format that can be
    # loaded and updated whenever the app is opened.
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)


def add_book(book):
    books = load_books()

    # Load the existing library first so adding a book does not
    # overwrite the user's previous entries.
    books.append(book)
    save_books(books)


def update_book(index, updated_book):
    books = load_books()

    # Check the index before replacing a book because the library
    # may have changed since the user selected an entry.
    if 0 <= index < len(books):
        books[index] = updated_book
        save_books(books)


def get_books():
    # Keep one consistent way for other files to retrieve the library.
    return load_books()
