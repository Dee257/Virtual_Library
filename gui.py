import tkinter as tk
from tkinter import ttk, messagebox

from database import (
    create_table,
    add_book,
    get_all_books,
    delete_book_by_id,
    get_book_by_title,
    update_progress
)

from recommendation import (
    recommend_books,
    smart_search,
)

create_table()


class VirtualLibraryGUI:

    def __init__(self, root):

        self.root = root

        self.root.title("AI Virtual Library")

        self.root.geometry("900x600")

        self.create_widgets()

    def create_widgets(self):

        heading = tk.Label(
            self.root,
            text="AI Virtual Library",
            font=("Arial", 18, "bold"),
        )

        heading.pack(pady=10)

        # ==========================================
        # FORM
        # ==========================================

        form_frame = tk.Frame(self.root)

        form_frame.pack(pady=10)

        tk.Label(
            form_frame,
            text="Title"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
        )

        self.title_entry = tk.Entry(
            form_frame,
            width=30,
        )

        self.title_entry.grid(
            row=0,
            column=1,
        )

        tk.Label(
            form_frame,
            text="Author"
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=5,
        )

        self.author_entry = tk.Entry(
            form_frame,
            width=30,
        )

        self.author_entry.grid(
            row=1,
            column=1,
        )

        tk.Label(
            form_frame,
            text="Genre"
        ).grid(
            row=2,
            column=0,
            padx=5,
            pady=5,
        )

        self.genre_entry = tk.Entry(
            form_frame,
            width=30,
        )

        self.genre_entry.grid(
            row=2,
            column=1,
        )

        tk.Label(
            form_frame,
            text="Pages"
        ).grid(
            row=3,
            column=0,
            padx=5,
            pady=5,
        )

        self.pages_entry = tk.Entry(
            form_frame,
            width=30,
        )

        self.pages_entry.grid(
            row=3,
            column=1,
        )

        # ==========================================
        # BUTTONS
        # ==========================================

        button_frame = tk.Frame(self.root)

        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Add Book",
            width=20,
            command=self.add_book,
        ).grid(
            row=0,
            column=0,
            padx=5,
        )

        tk.Button(
            button_frame,
            text="Refresh Library",
            width=20,
            command=self.load_books,
        ).grid(
            row=0,
            column=1,
            padx=5,
        )

        tk.Button(
            button_frame,
            text="Recommend Books",
            width=20,
            command=self.show_recommendations,
        ).grid(
            row=0,
            column=2,
            padx=5,
        )

        tk.Button(
            button_frame,
            text="Delete Book",
            width=20,
            command=self.delete_book,
        ).grid(
            row=0,
            column=3,
            padx=5,
        )

        tk.Button(
            button_frame,
            text="Update Progress",
            width=20,
            command=self.show_progress_window,
        ).grid(
            row=1,
            column=0,
            padx=4,
            pady=5,
        )

        tk.Button(
            button_frame,
            text="Smart Search",
            width=20,
            command=self.show_search_window,
        ).grid(
            row=0,
            column=5,
            padx=5,
        )

        tk.Button(
            button_frame,
            text="Show Progress",
            width=20,
            command=self.show_progress_bar,
        ).grid(
            row=1,
            column=1,
            padx=6,
            pady=5,
        )
        # ==========================================
        # TABLE
        # ==========================================

        columns = (
            "ID",
            "Title",
            "Author",
            "Genre",
            "Pages",
        )

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
        )

        for column in columns:

            self.tree.heading(
                column,
                text=column,
            )

            self.tree.column(
                column,
                width=150,
                anchor="center",
            )

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10,
        )

        self.load_books()

    # ==========================================
    # ADD BOOK
    # ==========================================

    def add_book(self):

        title = self.title_entry.get().strip()

        author = self.author_entry.get().strip()

        genre = self.genre_entry.get().strip()

        pages = self.pages_entry.get().strip()

        if (
            not title
            or not author
            or not genre
            or not pages
        ):
            messagebox.showerror(
                "Error",
                "All fields are required."
            )
            return

        try:
            pages = int(pages)

        except ValueError:

            messagebox.showerror(
                "Error",
                "Pages must be numeric."
            )

            return

        add_book(
            title,
            author,
            genre,
            pages,
        )

        messagebox.showinfo(
            "Success",
            "Book added successfully."
        )

        self.clear_fields()

        self.load_books()

    # ==========================================
    # LOAD BOOKS
    # ==========================================

    def load_books(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        books = get_all_books()

        for book in books:

            self.tree.insert(
                "",
                "end",
                values=book[:5],
            )

    # ==========================================
    # CLEAR FIELDS
    # ==========================================

    def clear_fields(self):

        self.title_entry.delete(
            0,
            tk.END,
        )

        self.author_entry.delete(
            0,
            tk.END,
        )

        self.genre_entry.delete(
            0,
            tk.END,
        )

        self.pages_entry.delete(
            0,
            tk.END,
        )

    # ==========================================
    # RECOMMENDATION
    # ==========================================

    def show_recommendations(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showerror(
                "Error",
                "Select a book first."
            )

            return

        values = self.tree.item(
            selected[0]
        )["values"]

        selected_title = values[1]

        books = get_all_books()

        recommendations = recommend_books(
            books,
            selected_title,
        )

        if not recommendations:

            messagebox.showinfo(
                "Recommendation",
                "No recommendations found."
            )

            return

        result = (
            f"Recommendations for "
            f"{selected_title}\n\n"
        )

        for title, score in recommendations:

            result += (
                f"{title}"
                f" (Score: {score:.2f})\n"
            )

        messagebox.showinfo(
            "Recommendations",
            result,
        )

    # ==========================================
    # SMART SEARCH
    # ==========================================

    def show_search_window(self):

        search_window = tk.Toplevel(
            self.root
        )

        search_window.title(
            "Smart Search"
        )

        search_window.geometry(
            "400x250"
        )

        tk.Label(
            search_window,
            text="Describe the book genre:"
        ).pack(
            pady=10
        )

        query_entry = tk.Entry(
            search_window,
            width=40,
        )

        query_entry.pack(
            pady=10
        )

        def perform_search():

            query = (
                query_entry
                .get()
                .strip()
            )

            if not query:

                messagebox.showerror(
                    "Error",
                    "Enter search text."
                )

                return

            books = get_all_books()

            if not books:

                messagebox.showerror(
                    "Error",
                    "No books available."
                )

                return

            result = smart_search(
                books,
                query,
            )

            if result is None:
                messagebox.showinfo(
                    "Search",
                    "No matching book found."
                )
                return

            messagebox.showinfo(
                "Best Match",
                f"Title : {result[1]}\n\n"
                f"Author : {result[2]}\n"
                f"Genre  : {result[3]}\n"
                f"Pages  : {result[4]}"
            )

        tk.Button(
            search_window,
            text="Search",
            command=perform_search,
        ).pack(
            pady=10
        )

    def delete_book(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showerror(
                "Error",
                "Select a book first."
            )

            return

        values = self.tree.item(
            selected[0]
        )["values"]

        book_id = values[0]

        title = values[1]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete '{title}'?"
        )

        if not confirm:
            return

        delete_book_by_id(book_id)

        self.load_books()

        messagebox.showinfo(
            "Success",
            f"'{title}' deleted successfully."
        )

    def show_progress_window(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showerror(
                "Error",
                "Select a book first."
            )

            return

        values = self.tree.item(
            selected[0]
        )["values"]

        title = values[1]

        progress_window = tk.Toplevel(
            self.root
        )

        progress_window.title(
            "Update Progress"
        )

        progress_window.geometry(
            "350x200"
        )

        tk.Label(
            progress_window,
            text=f"Book: {title}"
        ).pack(
            pady=10
        )

        tk.Label(
            progress_window,
            text="Current Page"
        ).pack()

        current_page_entry = tk.Entry(
            progress_window
        )

        current_page_entry.pack(
            pady=5
        )

        tk.Label(
            progress_window,
            text="Pages Per Day"
        ).pack()

        pages_per_day_entry = tk.Entry(
            progress_window
        )

        pages_per_day_entry.pack(
            pady=5
        )

        def save_progress():

            try:

                current_page = int(
                    current_page_entry.get()
                )

                pages_per_day = int(
                    pages_per_day_entry.get()
                )

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Enter valid numbers."
                )

                return

            update_progress(
                title,
                current_page,
                pages_per_day,
            )

            messagebox.showinfo(
                "Success",
                "Progress updated."
            )

            progress_window.destroy()

        tk.Button(
            progress_window,
            text="Save",
            command=save_progress,
        ).pack(
            pady=10
        )

    def show_progress_bar(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showerror(
                "Error",
                "Select a book first."
            )

            return

        values = self.tree.item(
            selected[0]
        )["values"]

        title = values[1]

        book = get_book_by_title(
            title
        )

        if not book:

            return

        total_pages = book[4]

        current_page = book[5]

        progress = (
            current_page /
            total_pages
        ) * 100

        progress_window = tk.Toplevel(
            self.root
        )

        progress_window.title(
            "Reading Progress"
        )

        progress_window.geometry(
            "400x200"
        )

        tk.Label(
            progress_window,
            text=f"Book: {title}",
            font=("Arial", 12, "bold")
        ).pack(
            pady=10
        )

        progress_bar = ttk.Progressbar(
            progress_window,
            orient="horizontal",
            length=300,
            mode="determinate"
        )

        progress_bar.pack(
            pady=20
        )

        progress_bar["value"] = progress

        tk.Label(
            progress_window,
            text=f"{progress:.2f}% Completed"
        ).pack(
            pady=10
        )

        tk.Label(
            progress_window,
            text=f"{current_page}/{total_pages} Pages"
        ).pack()
        
root = tk.Tk()

app = VirtualLibraryGUI(root)

root.mainloop()