import sqlite3
import os
from contextlib import contextmanager

DATABASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'databases'))
DATABASE_PATH = os.path.join(DATABASE_DIR, 'whitelist.db')

@contextmanager
def get_db():
    os.makedirs(DATABASE_DIR, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    try:
        yield conn
    finally:
        conn.close()

def initialize_database():
    with get_db() as conn:
        with conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS whitelist
                         (user_id INTEGER PRIMARY KEY)''')
            conn.execute('''CREATE TABLE IF NOT EXISTS warnings
                         (user_id INTEGER PRIMARY KEY, count INTEGER)''')

def add_to_whitelist(user_id):
    with get_db() as conn:
        with conn:
            conn.execute('INSERT OR IGNORE INTO whitelist (user_id) VALUES (?)', (user_id,))

def remove_from_whitelist(user_id):
    with get_db() as conn:
        with conn:
            conn.execute('DELETE FROM whitelist WHERE user_id = ?', (user_id,))

def is_whitelisted(user_id):
    with get_db() as conn:
        c = conn.cursor()
        c.execute('SELECT 1 FROM whitelist WHERE user_id = ?', (user_id,))
        result = c.fetchone()
        return result is not None

def get_warning_count(user_id):
    with get_db() as conn:
        c = conn.cursor()
        c.execute('SELECT count FROM warnings WHERE user_id = ?', (user_id,))
        result = c.fetchone()
        return result[0] if result else 0

def increment_warning_count(user_id):
    with get_db() as conn:
        with conn:
            current_count = get_warning_count(user_id)
            if current_count == 0:
                conn.execute('INSERT INTO warnings (user_id, count) VALUES (?, ?)', (user_id, 1))
            else:
                conn.execute('UPDATE warnings SET count = count + 1 WHERE user_id = ?', (user_id,))

def reset_warning_count(user_id):
    with get_db() as conn:
        with conn:
            conn.execute('DELETE FROM warnings WHERE user_id = ?', (user_id,))