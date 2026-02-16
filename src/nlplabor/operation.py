import sqlite3

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def get_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # HIBA: F-stringet használunk, ami lehetővé teszi a '1 OR 1=1' támadást
    query = f"SELECT * FROM users WHERE id = {user_id}"
    
    print(f"Végrehajtott lekérdezés: {query}")
    cursor.execute(query)
    return cursor.fetchall()
