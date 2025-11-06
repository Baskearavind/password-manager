import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "passwords.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")


def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Initializes the database using the schema.sql file."""
    conn = get_connection()
    cursor = conn.cursor()

    # Read schema SQL
    with open(SCHEMA_PATH, "r") as schema_file:
        schema_sql = schema_file.read()

    cursor.executescript(schema_sql)
    conn.commit()
    conn.close()


def insert_master_password(hash_value):
    """Stores hashed master password."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO master (master_hash) VALUES (?)", (hash_value,))
    conn.commit()
    conn.close()


def fetch_master_password():
    """Fetch stored master password hash."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT master_hash FROM master LIMIT 1")
    result = cursor.fetchone()

    conn.close()
    return result[0] if result else None


def add_password(website, username, encrypted_password):
    """Insert encrypted password record."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO passwords (website, username, password_encrypted) VALUES (?, ?, ?)",
        (website, username, encrypted_password),
    )
    conn.commit()
    conn.close()


def get_all_passwords():
    """Fetch all saved passwords."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, website, username, password_encrypted, created_at FROM passwords")
    rows = cursor.fetchall()

    conn.close()
    return rows


def delete_password(record_id):
    """Delete password by ID."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM passwords WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()


def update_password(record_id, website, username, encrypted_password):
    """Update password details."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE passwords SET website=?, username=?, password_encrypted=? WHERE id=?",
        (website, username, encrypted_password, record_id),
    )
    conn.commit()
    conn.close()
