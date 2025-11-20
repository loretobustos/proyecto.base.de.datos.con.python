#crear base de dato sql
import sqlite3
from sqlite3 import Error 
conexion=sqlite3.connect('empresa.sqlite3')  # me conecto

#try else se controlan los errores en pthon
try:
        #creando un cursor entre python  la base de datos
        cursor=conexion.cursor() #se a creado un cursor (llamador cursos)
        query="SELECT * FROM persona WHERE id=3"
        cursor.execute(query)
        registro=cursor.fetchone()   #lee el registro indicado
        print("Registro Indicado")
        print(registro)
except Error as ex:
        print("Ha ocurrido un error:",ex)
finally:  #cerrando coneccion
        conexion.close()
        print("La conexion ha sido cerrada...")


#tarea: ¿que pasa si el "id" no existe?