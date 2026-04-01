import mysql.connector
from db import get_db_connection

class AdopcionesService:

    @staticmethod
    def crear_solicitud(datos: dict):
        conexion = get_db_connection()
        if not conexion:
            print("❌ No se pudo conectar a la base de datos para guardar la adopción.")
            return False

        try:
            cursor = conexion.cursor()

            sql = """
                INSERT INTO solicitudes (
                    user_id, mascota_id, mensaje_motivo, estatus
                ) VALUES (
                    %(user_id)s, %(mascota_id)s, %(mensaje_motivo)s, %(estatus)s
                )
            """

            cursor.execute(sql, datos)
            conexion.commit()
            print("✅ ¡Éxito! Solicitud guardada en la tabla 'solicitudes'.")
            return True

        except Exception as e:
            print(f"❌ Error MySQL al guardar solicitud: {e}")
            return False

        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()