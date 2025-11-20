#crear base de dato sql
import sqlite3

conn=sqlite3.connect('empresa.sqlite3')  # me conecto

c=conn.cursor()   #cursor es un objeto de python que hace las veces de puente entre python y la bd

c.execute("""
    CREATE TABLE persona (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apellidos TEXT NOT NULL,
        nombres TEXT NOT NULL,
        edad INTEGER
    ),
    CREATE TABLE profesor (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apellidos TEXT NOT NULL,
        nombres TEXT NOT NULL,
        edad INTEGER
    )
""")
conn.commit()   #commit es una funcion que ejecuta 
conn.close()
