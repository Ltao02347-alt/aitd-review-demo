import sqlite3

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT id, email FROM users WHERE name = '" + username + "'")
    row = cur.fetchone()
    return {"id": row[0], "email": row[1]}

def average_age(users):
    total = 0
    for u in users:
        total += u["age"]
    return total / len(users)
