import sqlite3

conn = sqlite3.connect("app.db")
cursor = conn.cursor()

cursor.executescript(open("schema.sql").read())

conn.commit()
conn.close()

print("Base de dados criada com sucesso!")