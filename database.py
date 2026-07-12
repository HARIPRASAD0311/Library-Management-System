import sqlite3

def connect_db():
    """Establishes a connection to the database."""
    return sqlite3.connect("library.db")

def initialize_db():
    """Creates the books table if it doesn't already exist."""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            is_borrowed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def add_book(title, author):
    """Adds a new book to the library."""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    conn.commit()
    conn.close()

def get_all_books():
    """Fetches all books from the database."""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    conn.close()
    return books

def borrow_book(book_id):
    """Marks a book as borrowed if it is available."""
    conn = connect_db()
    cursor = conn.cursor()
    
    # Check if the book exists and is available
    cursor.execute("SELECT is_borrowed FROM books WHERE id = ?", (book_id,))
    result = cursor.fetchone()
    
    if result is None:
        conn.close()
        return "Book not found."
    elif result[0] == 1:
        conn.close()
        return "Book is already borrowed."
    
    # Update status
    cursor.execute("UPDATE books SET is_borrowed = 1 WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return "Book borrowed successfully!"