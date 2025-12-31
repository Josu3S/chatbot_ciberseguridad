import mysql.connector
from mysql.connector import Error


def conectar_bd():
    try:
        print("🔄 Intentando conectar a la base de datos...")
        conexion = mysql.connector.connect(
            host="207.241.225.162",  # Ejemplo: "localhost" o "IP del servidor"
            port=3306,  # Puerto de MariaDB
            user="josue",  # Usuario con permisos
            password="Josue123456789.",  # Contraseña del usuario
            database="testbdwan"  # Nombre de la BD
        )

        if conexion.is_connected():
            print("✅ Conexión exitosa a la base de datos")
            return conexion  # Retorna la conexión si fue exitosa
    except Error as e:
        print("\n❌ ERROR: No se pudo conectar a la base de datos.")
        print(f"🔎 Código de error: {e.errno}")
        print(f"📜 SQLState: {e.sqlstate}")
        print(f"💬 Mensaje: {e.msg}")
        print("⚠ Posibles soluciones según el error:")

        # Analizar errores comunes
        if e.errno == 1045:
            print("🔑 Error de autenticación: Verifica usuario y contraseña.")
        elif e.errno == 2003:
            print("🌍 No se puede conectar al servidor. ¿Está encendido y acepta conexiones remotas?")
        elif e.errno == 1049:
            print("📂 Base de datos no encontrada. ¿El nombre es correcto?")
        elif e.errno == 2005:
            print("🌐 Host incorrecto. ¿Usaste la dirección IP o nombre de dominio correcto?")
        elif e.errno == 1130:
            print("🚫 Acceso denegado. El servidor bloquea conexiones desde tu IP.")
        else:
            print("🔧 Intenta revisar los parámetros de conexión y el estado del servidor.")

        return None  # Retorna None si falla la conexión


def consultar_datos():
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM tu_tabla;")  # Cambia 'tu_tabla' por la real
            resultados = cursor.fetchall()

            for fila in resultados:
                print(fila)

        except Error as e:
            print(f"\n❌ Error en la consulta SQL: {e}")
        finally:
            cursor.close()
            conexion.close()
            print("🔌 Conexión cerrada")


# Ejecutar consulta de prueba
consultar_datos()

