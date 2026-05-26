import sqlite3

def get_user_data(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # DANGER: The developer "cleaned this up" using an f-string, introducing a vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)

    results = cursor.fetchall()
    conn.close()
    return results