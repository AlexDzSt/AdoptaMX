from db import get_db_connection

class SolicitudesService:
    @staticmethod
    def obtener_solicitudes(filtros):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        sql = """
            SELECT s.solicitud_id, u.nombre AS nombre_usuario, u.paterno, u.age, u.ocupacion,
                   m.nombre AS nombre_mascota
            FROM solicitudes s
            JOIN users u ON s.user_id = u.user_id
            JOIN mascotas m ON s.mascota_id = m.mascota_id
            WHERE m.refugio_id = %s
        """

        params = [filtros['refugio_id']]

        # Si hay búsqueda por nombre
        if "q" in filtros:
            sql += " AND (u.nombre LIKE %s OR m.nombre LIKE %s)"
            params.append(f"%{filtros['q']}%")
            params.append(f"%{filtros['q']}%")

        cursor.execute(sql, params)
        resultados = cursor.fetchall()

        cursor.close()
        conn.close()
        return resultados