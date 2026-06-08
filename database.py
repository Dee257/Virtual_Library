import sqlite3


DB_NAME = "library.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            genre TEXT NOT NULL,
            pages INTEGER NOT NULL,
            current_page INTEGER DEFAULT 0,
            pages_per_day INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


def add_book(title, author, genre, pages):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO books(title, author, genre, pages)
        VALUES (?, ?, ?, ?)
    """, (title, author, genre, pages))

    conn.commit()
    conn.close()


def get_all_books():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    conn.close()

    return books


def delete_book_by_id(book_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM books
        WHERE id = ?
        """,
        (book_id,)
    )

    conn.commit()

    conn.close()


def update_progress(title, current_page, pages_per_day):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET current_page=?,
            pages_per_day=?
        WHERE LOWER(title)=LOWER(?)
    """, (current_page, pages_per_day, title))

    conn.commit()
    conn.close()

def delete_book_by_name(title):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM books
        WHERE LOWER(title)=LOWER(?)
    """, (title,))

    conn.commit()
    conn.close()

def get_book_by_title(title):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM books
        WHERE LOWER(title)=LOWER(?)
        """,
        (title,)
    )

    book = cursor.fetchone()

    conn.close()

    return book