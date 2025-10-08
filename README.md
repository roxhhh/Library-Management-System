# 📖 Book Shelf - A Library Management System

Book Shelf is a sleek, modern web application for managing a personal or small library's book collection. Built with Python and Flask, it features a sophisticated dark-themed, card-based interface.

---

### ## ✨ Features

-   **Dashboard View:** A responsive, grid-based view of all books in the collection.
-   **Library Statistics:** At-a-glance stats for total, available, and borrowed books.
-   **CRUD Operations:** Full capabilities to **C**reate, **R**ead, **U**pdate, and **D**elete books.
-   **Borrow & Return:** Easily toggle a book's status between "Available" and "Borrowed".
-   **Live Search:** Filter the collection by title or author in real-time.
-   **Persistent Storage:** Book data is saved in an SQLite database, so it persists between server restarts.

---

### ## 🛠️ Tech Stack

-   **Backend:** Python, Flask
-   **Database:** SQLite
-   **Frontend:** HTML5, CSS3
-   **Font:** Google Fonts (Poppins)

---

### ## 📂 Project Structure

library_app/
├── app.py              # Main Flask application logic
├── schema.sql          # Database table schema
├── library.db          # SQLite database file (created on init)
├── static/
│   └── style.css       # All CSS styles
└── templates/
├── index.html      # Main dashboard page
└── edit_book.html  # Page for editing a book

---

### ## 🚀 Getting Started

Follow these instructions to get a local copy of the project up and running.

#### ### Prerequisites

-   Python 3.x
-   `pip` package manager

#### ### Installation & Setup

1.  **Clone the repository** (or download the source code):
    ```sh
    git clone [https://github.com/roxhhh/Library-Management-System.gitt](https://github.com/roxhhh/Library-Management-System.git)
    cd library_app
    ```

2.  **Create and activate a virtual environment** (Recommended):
    ```sh
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies**:
    ```sh
    pip install Flask
    ```

4.  **Initialize the database** (This is a one-time command):
    ```sh
    python -c "from app import init_db; init_db()"
    ```
    This will create a `library.db` file in your project folder.

5.  **Run the Flask application**:
    ```sh
    python app.py
    ```

6.  Open your web browser and navigate to `http://127.0.0.1:5000/`.