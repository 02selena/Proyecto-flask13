import mysql.connector

def obtener_conexion():

    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",  # Cambiar por tu contraseña
        database="proyecto_flask"
    )

    return conexion