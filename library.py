import tkinter as tk
from tkinter import messagebox
import json
import os

# ===========================
# 0. CONSTANTS
# ===========================

VERSION = "1"
FILE_NAME = "library.json"

COLOR_BG = "#2C3E50"
COLOR_BTN_ADD = "#27AE60"
COLOR_BTN_DELETE = "#C0392B"
COLOR_BTN_CHECKOUT = "#F39C12"
COLOR_TEXT = "#ECF0F1"

# ===========================
# 1. BACKEND (Logic Part)
# ===========================

class Book():
    def __init__(self, name, author, status="Available"):
        self.name = name
        self.author = author
        self.status = status
    
    def to_dict(self):
        return {"name": self.name, "author": self.author, "status": self.status}
    
    def __str__(self):
        status_icon = "►" if self.status == "Available" else "🔒"
        return f"{status_icon} {self.name} - {self.author} ({self.status})"

class Library():
    def __init__(self):
        self.books = []
        self.file_name = FILE_NAME
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.file_name):
            return
        try:
            with open(self.file_name, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.books = []
            for item in data:
                self.books.append(Book(item["name"], item["author"], item["status"]))
        except (json.JSONDecodeError, KeyError):
            pass

    def save_data(self):
        list_ = [b.to_dict() for b in self.books]
        with open(self.file_name, "w", encoding="utf-8") as f:
            json.dump(list_, f, ensure_ascii=False, indent=4)

    def add_book(self, new_book):
        self.books.append(new_book)
        self.save_data()

    def delete_book_by_index(self, index):
        del self.books[index]
        self.save_data()

    def toggle_status(self, index):
        book = self.books[index]
        if book.status == "Available":
            book.status = "Checked Out"
            message = f"'{book.name}' has been checked out."
        else:
            book.status = "Available"
            message = f"'{book.name}' has been returned."
        self.save_data()
        return message

# ===========================
# 2. INTERFACE FUNCTIONS
# ===========================

def add_button_clicked():
    name = entry_name.get()
    author = entry_author.get()
    if name == "" or author == "":
        messagebox.showwarning("Error", "Please do not leave any fields empty!")
    else:
        my_library.add_book(Book(name, author))
        refresh_list()
        entry_name.delete(0, tk.END)
        entry_author.delete(0, tk.END)

def delete_button_clicked():
    selected = list_box.curselection()
    if not selected:
        messagebox.showwarning("Warning", "You have not selected a book to delete!")
        return
    if messagebox.askyesno("Delete", "Are you sure?"):
        my_library.delete_book_by_index(selected[0])
        refresh_list()

def checkout_button_clicked():
    selected = list_box.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a book from the list!")
        return
    result_message = my_library.toggle_status(selected[0])
    refresh_list()
    messagebox.showinfo("Operation Successful", result_message)

def refresh_list():
    list_box.delete(0, tk.END)
    for i, book in enumerate(my_library.books):
        list_box.insert(tk.END, str(book))
        if book.status == "Available":
            list_box.itemconfig(i, {'fg': '#2ecc71'})
        else:
            list_box.itemconfig(i, {'fg': '#e74c3c'})

# ===========================
# 3. MAIN - GUI SETUP
# ===========================

def main():
    global entry_name, entry_author, list_box, my_library

    my_library = Library()

    window = tk.Tk()
    window.title(f"Library Pro v{VERSION}")
    window.geometry("400x450")
    window.configure(bg=COLOR_BG)

    # Title
    tk.Label(window, text="📚 Library Management", font=("Verdana", 18, "bold"),
             bg=COLOR_BG, fg="#F1C40F").pack(pady=20)

    # Input Form
    form_frame = tk.Frame(window, bg=COLOR_BG)
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Book Name:", font=("Verdana", 10),
             bg=COLOR_BG, fg=COLOR_TEXT).grid(row=0, column=0, padx=10, sticky="e")
    entry_name = tk.Entry(form_frame, font=("Verdana", 10), width=25)
    entry_name.grid(row=0, column=1, pady=5)

    tk.Label(form_frame, text="Author Name:", font=("Verdana", 10),
             bg=COLOR_BG, fg=COLOR_TEXT).grid(row=1, column=0, padx=10, sticky="e")
    entry_author = tk.Entry(form_frame, font=("Verdana", 10), width=25)
    entry_author.grid(row=1, column=1, pady=5)

    # Add Button
    tk.Button(window, text="SAVE BOOK", command=add_button_clicked,
              bg=COLOR_BTN_ADD, fg="white", font=("Verdana", 12, "bold"),
              relief="flat", cursor="hand2").pack(pady=8, fill="x", padx=40)

    # Book List
    list_frame = tk.Frame(window, bg=COLOR_BG)
    list_frame.pack(pady=10, padx=20, fill="both", expand=True)

    scrollbar = tk.Scrollbar(list_frame)
    scrollbar.pack(side="right", fill="y")

    list_box = tk.Listbox(list_frame, font=("Consolas", 11, "bold"), bg="#34495E", fg="white",
                          yscrollcommand=scrollbar.set, borderwidth=0,
                          highlightthickness=0, height=5)
    list_box.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=list_box.yview)

    # Bottom Buttons
    bottom_button_frame = tk.Frame(window, bg=COLOR_BG)
    bottom_button_frame.pack(pady=20)

    tk.Button(bottom_button_frame, text="CHECK OUT / RETURN", command=checkout_button_clicked,
              bg=COLOR_BTN_CHECKOUT, fg="white", font=("Verdana", 10, "bold"),
              relief="flat", cursor="hand2").pack(side="left", padx=10, ipadx=10, ipady=5)

    tk.Button(bottom_button_frame, text="DELETE", command=delete_button_clicked,
              bg=COLOR_BTN_DELETE, fg="white", font=("Verdana", 10, "bold"),
              relief="flat", cursor="hand2").pack(side="left", padx=10, ipadx=10, ipady=5)

    refresh_list()
    window.mainloop()

if __name__ == "__main__":
    main()