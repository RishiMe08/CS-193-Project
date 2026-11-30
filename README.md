# CS-193-Project

# BookMatch

BookMatch is a Python desktop application that helps readers organize their books and discover new books based on their reading preferences.

## The Problem

Choosing a new book can be difficult when there are so many options available. Readers may not know which books match their interests, and it can be hard to keep track of books they have already read.

BookMatch aims to make reading more enjoyable and organized by allowing users to maintain a personal library, rate books, and receive recommendations based on their preferences.

## How It Works

BookMatch begins with a login or registration screen. Each user has their own library and reading preferences.

After creating an account, users complete a survey about their favorite genres, themes, reading styles, book lengths, and story types. These preferences help BookMatch find books that may interest them.

Users can:
- Add books to their personal library.
- Rate books they have read.
- Search their library by title or author.
- Update their reading preferences.
- Receive book recommendations based on their survey answers, favorite authors, and highly rated books.

BookMatch uses the Google Books API to find book information and recommendations. User accounts, book information, and preferences are stored locally in JSON files.

### System Diagram

![BookMatch system diagram](chart.png)

## Tech Stack

- **Language:** Python
- **GUI:** Tkinter
- **External API:** Google Books API
- **Data storage:** JSON files
- **Libraries:** `python-dotenv`, `certifi`, `hashlib`, `pathlib`, `json`
- **Version control:** Git and GitHub

Tkinter is included with many Python installations. The other required packages can be installed using the setup instructions below.

## Setup Instructions

### 1. Clone the repository

Open a terminal and run:

```bash
git clone https://github.com/RishiMe08/CS-193-Project.git
cd CS-193-Project
```

### 2. Check Python

BookMatch requires Python 3.

Check your installed version:

python3 --version

If Python is not installed, download it from [python.org](https://www.python.org/downloads/).

### 3. Install the required packages

Run:

python3 -m pip install python-dotenv certifi

### 4. Set up the Google Books API key

BookMatch uses the Google Books API to retrieve book information.

Create a file named `.env` in the project's root directory. Add your Google Books API key using this format:

GOOGLE_BOOKS_API_KEY=your_api_key_here

Replace `your_api_key_here` with your own API key.

Do not share or commit your `.env` file to GitHub.

### 5. Run BookMatch

Start the application from the project folder:

python3 Main.py

The BookMatch window should open.

On Windows, you may need to use:

python Main.py

## Example Usage

### Example Input

A user creates an account and completes the survey with these preferences:

| Survey question | Example selection |
|---|---|
| Genres | Fantasy, Mystery |
| Themes | Adventure, Problem Solving |
| Reading style | Plot twists, Fast-paced |
| Book length | Medium-length books |
| Story types | Imaginary worlds, Detective stories |

The user then adds books to their library and rates books they have read.

### Example Output

BookMatch uses the user's preferences and library information to find matching books.

A recommendation card may display:

Title: Example Book
Author: Example Author
Rating: 4.5

The actual recommendations depend on the user's survey answers, saved books, ratings, and the results returned by Google Books.

## Roadmap

- [x] Create the main BookMatch home screen.
- [x] Create account registration and login.
- [x] Store user information separately for each account.
- [x] Create a multi-question survey with multiple selections.
- [x] Save and load user reading preferences.
- [x] Allow users to add books to their library.
- [x] Allow users to rate books.
- [x] Display a user's personal book library.
- [x] Search the library by book title or author.
- [x] Connect BookMatch to the Google Books API.
- [x] Generate recommendations using reading preferences and book ratings.
- [ ] Continue improving recommendation relevance.
- [ ] Improve the user interface and add more reading features.
- [ ] Add reading progress tracking
- [ ] Add daily reading streaks

## Demo

https://www.youtube.com/watch?v=Pp4v_bk-0a0


## Repository

[BookMatch GitHub Repository](https://github.com/RishiMe08/CS-193-Project)

