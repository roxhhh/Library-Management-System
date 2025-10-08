-- Drop the table if it already exists to ensure a clean start.
DROP TABLE IF EXISTS books;

-- Create the books table.
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    status TEXT NOT NULL
);