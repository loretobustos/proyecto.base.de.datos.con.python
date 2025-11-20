#crear base de dato sql
import sqlite3

conn=sqlite3.connect('empresa.sqlite3')  # me conecto
c=conn.cursor()   #cursor es un objeto de python que hace las veces de puente entre python y la bd

#insertando un registro en la tabla: forma 1
#query="INSERT INTO persona (apellidos, nombres, edad) VALUES ('Gutierrez','Javiera',23)"
#c.execute(query)
#lo comente para realizar la forma 2


#forma2
#insertando varias personas a la tabla persona: forma 2

datos=[
    ('Loreto', 'Bustos', 37),
    ('Jorge', 'Gonzalez', 63),
    ('Sofia', 'Gonzalez', 13),
    ('Raquel', 'Gonzalez', 6),
    ('Sara', 'Gonzalez', 6)
]
c.executemany("INSERT INTO persona (apellidos, nombres, edad) VALUES (?,?,?)",datos)


conn.commit()   #commit es una funcion que ejecuta 
conn.close()