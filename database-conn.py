import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY, 
    name TEXT NOT NULL, 
    password TEXT NOT NULL)
    ''')

users = [(1 , 'Pedri' , '23Pedri03') ,
         (2 , 'Will' , 'will123') ,
         (3 , 'Parker' , '!Parker78')]

cursor.executemany('INSERT INTO people VALUES (?, ?, ?)', users)

cursor.execute('SELECT * FROM people')
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.commit()
conn.close()
