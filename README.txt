- Library Pro v1 -

A simple desktop library management application built with Python and Tkinter. Track your books, manage checkouts, and keep your personal library organized.

* Features

- Add books with title and author
- Mark books as Checked Out or Available
- Delete books from the library
- Color-coded list (green = available, red = checked out)
- Data is automatically saved to a local JSON file and persists between sessions

* Requirements

- Python 3.7+
- tkinter

No external dependencies required.

* How to Run

Clone the repository:

	git clone https://github.com/efekovic/library.git
	cd library

Run the application:

	python library.py

* Usage

Add a book - Fill in Book Name & Author Name, click SAVE BOOK
Check out a book - Select a book from the list, click CHECK OUT / RETURN
Return a book - Select a checked-out book, click CHECK OUT / RETURN
Delete a book - Select a book from the list, click DELETE

* Data Storage

Book data is saved locally in "library.json" in the same directory as the script. This file is excluded from version control via ".gitignore" to protect your personal data.