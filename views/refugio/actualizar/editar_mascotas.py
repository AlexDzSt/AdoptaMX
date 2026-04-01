import flet as ft
from config.theme import Colores, Componentes
from services.mascotas_service import MascotasService

def vista_editar_mascota(page: ft.Page):
    if not hasattr(page, "session_staff_id"):
        page.go("/login_staff")
        return ft.View(route="/editar_mascota")

    lista_inventario = ft.Column(spacing= 15)

    def cargar_inventario(busqueda = None):
        try:
            datos = MascotasService.obtener_inventario(page.session_refugio_id, busqueda)
        except Exception as e:
            print(f"Error al cargar inventario: {e}")
            datos = []

        lista_inventario.controls.clear()

        if not datos:
            lista_inventario.controls.append(
                Componentes.placeholder_vacio("No tienes mascotas publicadas. Agrega una para que aparezca aquí.")
            )
        else:
            def ir_a_editar(mascota_seleccionada):
                page.mascota_editar = mascota_seleccionada
                Componentes.navegar(page, "/form_editar")

            for mascota in datos:
                lista_inventario.controls.append(
                    Componentes.inventario(mascota=mascota, al_editar=ir_a_editar)
                )

        page.update()

    cargar_inventario()

    return ft.View(
        route="/editar_mascotas",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion_refugio(page, index_actual=2),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=0,
                    controls=[
                        ft.Container(
                            padding=ft.Padding(25, 20, 25, 10),
                            bgcolor="white",
                            content=ft.Column(spacing=15, controls=[
                                Componentes.header_staff(page),
                                Componentes.buscador("Buscar mascota por nombre...", cargar_inventario)
                            ])
                        ),

                    ft.Container(
                            expand=True,
                            padding=ft.Padding(25, 15, 25, 20),
                            content=ft.Column(
                                expand=True,
                                scroll=ft.ScrollMode.AUTO,
                                controls=[
                                    ft.Text("Inventario de Mascotas", weight="bold", size=14, color=Colores.TEXTO_SECUNDARIO),
                                    lista_inventario
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )

