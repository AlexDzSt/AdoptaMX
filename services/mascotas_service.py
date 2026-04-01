import mysql.connector
from db import get_db_connection

class MascotasService:
    @staticmethod
    def obtener_mascotas(filtros=None):
        conexion = get_db_connection()
        if not conexion:
            return []

        try:
            cursor = conexion.cursor(dictionary=True)
            sql = "SELECT * FROM mascotas WHERE 1=1"
            params = {}

            if filtros:
                if "especie" in filtros and filtros["especie"] and filtros["especie"] != "Todos":
                    sql += " AND especie = %(especie)s"
                    params["especie"] = filtros["especie"]

                if "q" in filtros and filtros["q"]:
                    sql += " AND (nombre LIKE %(q)s OR raza LIKE %(q)s OR descripcion LIKE %(q)s)"
                    params["q"] = f"%{filtros['q']}%"

            sql += " ORDER BY mascota_id DESC"

            cursor.execute(sql, params)
            return cursor.fetchall()

        except Exception as e:
            print(f"❌ Error en MascotasService: {e}")
            return []
        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()

    @staticmethod
    def agregar_mascota(datos: dict):
        conexion = get_db_connection()
        if not conexion: return False
        try:
            cursor = conexion.cursor()
            # 🌟 Ajustado a tus columnas exactas: descripcion y opinion_rescatista
            sql = """
                INSERT INTO mascotas (
                    refugio_id, especie, nombre, edad, raza,
                    tamano, genero, socializacion, independencia,
                    descripcion, opinion_rescatista, foto
                ) VALUES (
                    %(refugio_id)s, %(especie)s, %(nombre)s, %(edad)s, %(raza)s,
                    %(tamano)s, %(genero)s, %(socializacion)s, %(independencia)s,
                    %(descripcion)s, %(opinion_rescatista)s, %(foto)s
                )
            """
            cursor.execute(sql, datos)
            conexion.commit()
            return True
        except Exception as e:
            print(f"❌ Error al guardar mascota: {e}")
            return False
        finally:
            cursor.close()
            conexion.close()

    # 🌟 AQUÍ ESTÁ LA FUNCIÓN NUEVA QUE ARREGLA EL ERROR 🌟
    @staticmethod
    def obtener_inventario(refugio_id, busqueda=None):
        conexion = get_db_connection()
        if not conexion:
            return []

        try:
            cursor = conexion.cursor(dictionary=True)
            sql = "SELECT * FROM mascotas WHERE refugio_id = %(refugio_id)s"
            params = {"refugio_id": refugio_id}

            if busqueda:
                sql += " AND (nombre LIKE %(q)s OR raza LIKE %(q)s)"
                params["q"] = f"%{busqueda}%"

            sql += " ORDER BY mascota_id DESC"

            cursor.execute(sql, params)
            return cursor.fetchall()

        except Exception as e:
            print(f"❌ Error al obtener inventario: {e}")
            return []
        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()