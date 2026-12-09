import sqlite3

# TODO: if your DB path is different, change this string:
conn = sqlite3.connect("recipes.db")
cur = conn.cursor()

cur.execute("""
    ALTER TABLE users
    ADD COLUMN email TEXT UNIQUE NOT NULL DEFAULT '';
""")

conn.commit()
conn.close()
print("Done adding email column.")