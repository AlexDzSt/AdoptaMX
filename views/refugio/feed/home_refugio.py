import flet as ft
from config.theme import Colores, Componentes
from services.solicitudes_service import SolicitudesService

def vista_home_refugio(page: ft.Page):

    if not hasattr(page, "session_staff_id"):
        page.go("/login_staff")
        return ft.View(route="/home_refugio")

    lista_solicitudes = ft.Column(spacing=15)

    def cargar_solicitudes(busqueda=None):
        filtros = {"refugio_id": page.session_refugio_id}
        if busqueda: filtros["q"] = busqueda

        try: datos = SolicitudesService.obtener_solicitudes(filtros)
        except: datos = []

        lista_solicitudes.controls.clear()

        if not datos:
            lista_solicitudes.controls.append(Componentes.placeholder_vacio("No hay solicitudes pendientes"))
        else:
            for sol in datos:
                lista_solicitudes.controls.append(
                    Componentes.tarjeta_solicitud(
                        nombre=f"{sol['nombre_usuario']} {sol['paterno']}",
                        edad=sol['age'],
                        ocupacion=sol['ocupacion'],
                        motivo=f"Interesado en: {sol['nombre_mascota']}",
                        accion=lambda _, s=sol: Componentes.navegar(page, f"/detalle_solicitud/{s['solicitud_id']}")
                    )
                )
        page.update()

    # Ejecución inicial
    cargar_solicitudes()

    return ft.View(
        route="/home_refugio",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion_refugio(page, index_actual=0),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.Container(
                            padding=ft.Padding(25, 20, 25, 10), bgcolor="white",
                            content=ft.Column(spacing=15, controls=[
                                Componentes.header_staff(page),
                                Componentes.buscador("Buscar solicitud...", cargar_solicitudes)
                            ])
                        ),
                        ft.Container(
                            expand=True, padding=ft.Padding(25, 15, 25, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                controls=[
                                    ft.Text("Solicitudes recientes", weight="bold", size=14, color=Colores.TEXTO_SECUNDARIO),
                                    lista_solicitudes
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )