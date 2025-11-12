import sqlite3

DB_NAME = "library.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS authors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            bio TEXT
                   )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS readers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            ticket_number TEXT UNIQUE
                  )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            author_id INTEGER,
            is_borrowed BOOLEAN DEFAULT 0,
            FOREIGN KEY(author_id) REFERENCES authors_id
                )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS borrowings (
            id INTEGER PRIMARY KEY AUTOINCREMENT ,
            book_id INTEGER ,
            reader_id INTEGER,
            borrow_date TEXT DEFAULT CURRENT_TIMESTAMP,
            return_date TEXT,
            FOREIGN KEY(book_id) REFERENCES books_id,
            FOREIGN KEY(reader_id) REFERENCES readers_id
              )
        """)

        cursor.execute("""
        CREATE VIEW IF NOT EXISTS borrowed_books_view AS
        SELECT 
            b.title AS book_title ,
            a.name AS author_name,
            r.name AS reader_name ,
            br.borrow_date
        FROM borrowings br
        JOIN books b ON br.book_id = b.id
        JOIN authors a ON b.author_id= a.id
        JOIN readers r ON br.reader_id = r.id
        WHERE b.is_borrowed = 1
        """)

        