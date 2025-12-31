import mysql.connector
from mysql.connector import Error

def conectar_bd():
    try:
        # Conectar a la base de datos
        conexion = mysql.connector.connect(
            host="localhost",       # Ejemplo: "localhost" o IP del servidor
            port=3306,                # Puerto de MariaDB
            user="root",        # Usuario con permisos
            password="root", # Contraseña del usuario
            database="usuarios" # Nombre de la BD
        )

        if conexion.is_connected():
            print("✅ Conexión exitosa a la base de datos")
            return conexion  # Retorna la conexión si fue exitosa
    except Error as e:
        print(f"❌ Error al conectar a la base de datos: {e}")
        return None

def consultar_datos():
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM usuarios;")  # Cambia 'tu_tabla' por el nombre real
            resultados = cursor.fetchall()

            for fila in resultados:
                print(fila)  # Imprime cada fila de la tabla

        except Error as e:
            print(f"❌ Error en la consulta: {e}")

        finally:
            cursor.close()
            conexion.close()
            print("🔌 Conexión cerrada")

# Ejecutar consulta de prueba
consultar_datos()
