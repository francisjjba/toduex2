import sqlite3

DB_NAME = "todos.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        desc TEXT,
        status TEXT DEFAULT 'pendinG',
        created DATETIME DEFAULT CURRENT_TIMESTAMP
        )
'''
    )

    conn.commit()
    conn.close 

    if __name__ == "__main__":
        init_db()