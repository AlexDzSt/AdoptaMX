import flet as ft
from db import get_db_connection
from config.theme import Colores, Componentes
import datetime

def vista_notificaciones(page: ft.Page):

    def crear_item_timeline(fecha, folio, mascota, edad, sexo, talla, raza, socializacion, estatus):
        # Asignamos color al badge
        color_punto = "#2ECC71"
        if estatus == "Rechazada": color_punto = "red"
        elif estatus == "Aprobada": color_punto = "blue"

        tarjeta = ft.Container(
            border=ft.Border.all(1, Colores.INPUT_BG),
            border_radius=16,
            padding=20,
            bgcolor="white",
            shadow=ft.BoxShadow(blur_radius=8, color=ft.colors.with_opacity(0.03, "black")),
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("¡Solicitud de adopción recibida!", size=15, weight="w900", color=Colores.TEXTO_PRIMARIO),
                    ft.Text(f"Adopción #{folio}", size=14, weight="bold", color=Colores.TEXTO_PRIMARIO),
                    ft.Container(height=5),

                    Componentes.fila_detalle("Nombre:", mascota),
                    Componentes.fila_detalle("Edad:", f"{edad} años"),
                    Componentes.fila_detalle("Sexo:", sexo),
                    Componentes.fila_detalle("Talla:", talla),
                    Componentes.fila_detalle("Raza:", raza),
                    Componentes.fila_detalle("Socialización:", socializacion),
                    Componentes.fila_detalle("Estado:", Componentes.badge_estado(estatus, color_punto)),
                ]
            )
        )

        linea_tiempo = ft.Column(
            horizontal_alignment="center",
            spacing=0,
            controls=[
                ft.Container(
                    width=32, height=32, border_radius=16, bgcolor=Colores.PRIMARIO,
                    alignment=ft.Alignment(0,0),
                    content=ft.Icon(ft.Icons.PETS, size=16, color="white")
                ),
                ft.Container(width=2, expand=True, bgcolor="#D6E4FF")
            ]
        )

        return ft.Column(
            spacing=15,
            controls=[
                ft.Text(fecha, size=18, weight="w900", color=Colores.TEXTO_PRIMARIO),
                ft.Row(
                    vertical_alignment="stretch",
                    spacing=15,
                    controls=[linea_tiempo, ft.Container(expand=True, content=tarjeta)]
                )
            ]
        )

    # --- 2. LÓGICA DE BASE DE DATOS ---
    lista_notificaciones = ft.Column(spacing=20, scroll=ft.ScrollMode.AUTO)

    try:
        user_id = 1 # Simulado por ahora
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        # Asegúrate de que tu tabla se llame así en tu BD
        sql = """
            SELECT A.application_id, A.estado_solicitud as estatus, A.fecha_solicitud as created_at,
                   P.nombre as nombre_mascota, P.raza, P.edad_meses, P.especie as genero, P.especie as tamanio, P.estado_adopcion as nivel_socializacion
            FROM SolicitudesAdopcion A
            JOIN Mascotas P ON A.mascota_id = P.mascota_id
            WHERE A.user_id = %s
            ORDER BY A.fecha_solicitud DESC
        """
        cursor.execute(sql, (user_id,))
        resultados = cursor.fetchall()
        cursor.close()
        connection.close()

        if resultados:
            for row in resultados:
                fecha_obj = row['created_at']
                fecha_str = fecha_obj.strftime("%d/%m/%y") if isinstance(fecha_obj, datetime.datetime) else "Hoy"
                folio_str = str(row['application_id']).zfill(6)

                lista_notificaciones.controls.append(crear_item_timeline(
                    fecha_str, folio_str, row['nombre_mascota'], str(row['edad_meses'] // 12),
                    row.get('genero', 'N/A'), row.get('tamanio', 'Mediano'), row['raza'],
                    row.get('nivel_socializacion', 'Alta'), row['estatus']
                ))
        else:
            # Tarjeta Mockup de prueba
            lista_notificaciones.controls.append(crear_item_timeline(
                "Hoy", "000123", "Firulais", "2", "Macho", "Mediana", "Mestizo", "Alta", "Pendiente"
            ))

    except Exception as e:
        print(f"Error BD: {e}")
        lista_notificaciones.controls.append(ft.Text("Error al cargar notificaciones.", color="red"))


    return ft.View(
        route="/notificaciones",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=None),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        # Título y Header
                        ft.Container(
                            padding=ft.Padding(10, 10, 10, 10),
                            content=ft.Column(
                                controls=[
                                    Componentes.header_logo_atras(on_back=lambda _: page.go("/perfil")),
                                    ft.Container(
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Text("Notificaciones", size=22, weight="w900", color=Colores.TEXTO_PRIMARIO)
                                    )
                                ]
                            )
                        ),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(25, 10, 25, 20),
                            content=lista_notificaciones
                        )
                    ]
                )
            )
        ]
    )