# library_app/app.py

import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'a_very_secret_key_for_sqlite_project'
DATABASE = 'library.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with app.app_context():
        db = get_db_connection()
        with open('schema.sql', 'r') as f:
            db.executescript(f.read())
        db.commit()
        db.close()

@app.route('/')
def index():
    conn = get_db_connection()
    
    total_books = conn.execute('SELECT COUNT(*) FROM books').fetchone()[0]
    available_books = conn.execute("SELECT COUNT(*) FROM books WHERE status = 'Available'").fetchone()[0]
    borrowed_books = conn.execute("SELECT COUNT(*) FROM books WHERE status = 'Borrowed'").fetchone()[0]
    
    stats = {
        'total': total_books,
        'available': available_books,
        'borrowed': borrowed_books
    }

    query = request.args.get('query')
    
    if query:
        books = conn.execute(
            'SELECT * FROM books WHERE title LIKE ? OR author LIKE ?',
            ('%' + query + '%', '%' + query + '%')
        ).fetchall()
    else:
        books = conn.execute('SELECT * FROM books ORDER BY title').fetchall()
        
    conn.close()
    
    return render_template('index.html', books=books, stats=stats)

@app.route('/add_book', methods=['POST'])
def add_book():
    title = request.form.get('title')
    author = request.form.get('author')

    if not title or not author:
        flash('Error: Please fill in all fields to add a book.')
    else:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO books (title, author, status) VALUES (?, ?, ?)',
            (title, author, 'Available')
        )
        conn.commit()
        conn.close()
        flash(f"Success: Book '{title}' was added!")
        
    return redirect(url_for('index'))

@app.route('/borrow_book/<int:book_id>', methods=['POST'])
def borrow_book(book_id):
    conn = get_db_connection()
    conn.execute('UPDATE books SET status = ? WHERE id = ?', ('Borrowed', book_id))
    conn.commit()
    conn.close()
    flash('Book borrowed.')
    return redirect(url_for('index'))

@app.route('/return_book/<int:book_id>', methods=['POST'])
def return_book(book_id):
    conn = get_db_connection()
    conn.execute('UPDATE books SET status = ? WHERE id = ?', ('Available', book_id))
    conn.commit()
    conn.close()
    flash('Book returned.')
    return redirect(url_for('index'))
    
@app.route('/edit_book/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (book_id,)).fetchone()

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']

        if not title or not author:
            flash('Title and Author cannot be empty.')
            return render_template('edit_book.html', book=book)

        conn.execute('UPDATE books SET title = ?, author = ? WHERE id = ?', (title, author, book_id))
        conn.commit()
        conn.close()
        flash('Book details updated!')
        return redirect(url_for('index'))
    
    conn.close()
    if book is None:
        flash("Book not found!")
        return redirect(url_for('index'))
    return render_template('edit_book.html', book=book)

@app.route('/delete_book/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM books WHERE id = ?', (book_id,))
    conn.commit()
    conn.close()
    flash('The book was successfully deleted.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)