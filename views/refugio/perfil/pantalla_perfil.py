import flet as ft
from config.theme import Colores, Componentes

def vista_perfil_refugio(page: ft.Page):
    if not hasattr(page, "session_staff_id"):
        page.go("/login_staff")
        return ft.View(route="/perfil_refugio")

    def cerrar_sesion(e):
        if hasattr(page, "session_staff_id"): delattr(page, "session_staff_id")
        if hasattr(page, "session_refugio_id"): delattr(page, "session_refugio_id")

        page.snack_bar = ft.SnackBar(ft.Text("Sesión cerrada correctamente"), bgcolor="blue")
        page.snack_bar.open = True
        Componentes.navegar(page, "/login_staff")

    return ft.View(
        route="/perfil_refugio",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion_refugio(page, index_actual=3),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(25, 30, 25, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=20,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Column(
                                        horizontal_alignment="center",
                                        spacing=8,
                                        controls=[
                                            ft.Image(
                                                src="arqui.jpg",
                                                width=100,
                                                height=100,
                                                border_radius=20,
                                                fit="cover"
                                            ),
                                            ft.Text("Refugio San Roque", size=22, weight="bold"),
                                            ft.Text(f"Staff Activo: {page.session_staff_id}", color=Colores.TEXTO_SECUNDARIO),
                                        ]
                                    ),

                                    ft.Container(
                                        padding=ft.Padding(0, 15, 0, 5), # Sustituye al viejo padding.only (Izq, Arriba, Der, Abajo)
                                        alignment=ft.Alignment(-1, 0),   # -1 significa totalmente a la izquierda, 0 centrado vertical
                                        content=ft.Text("ADMINISTRACIÓN", size=12, weight="bold", color=Colores.GRIS_MEDIO)
                                    ),

                                    Componentes.visor_mapa(lat="19.4326", lon="-99.1332", zoom=15),

                                    Componentes.boton_menu_refugio("Ubicación y Contacto", "search.svg", lambda _: print("Editar ubicación")),
                                    Componentes.boton_menu_refugio("Equipo y Voluntarios", "heart.svg", lambda _: print("Ver equipo")),
                                    Componentes.boton_menu_refugio("Documentos Legales", "documentos.svg", lambda _: print("Ver documentos")),

                                    ft.Container(
                                        padding=ft.Padding(0, 15, 0, 5),
                                        alignment=ft.Alignment(-1, 0),
                                        content=ft.Text("ACTIVIDAD", size=12, weight="bold", color=Colores.GRIS_MEDIO)
                                    ),

                                    Componentes.boton_menu_refugio("Historial de Adopciones", "Like filled.svg", lambda _: print("Ver historial")),
                                    Componentes.boton_menu_refugio("Alertas de Solicitudes", "Notification.svg", lambda _: print("Configurar alertas")),

                                    ft.Container(height=15),

                                    ft.Container(
                                        on_click=cerrar_sesion,
                                        padding=15,
                                        border_radius=25,
                                        bgcolor="#FFF0F0",
                                        content=ft.Row(
                                            alignment="center",
                                            spacing=10,
                                            controls=[
                                                ft.Image(src="salir.svg", width=20, color="red"),
                                                ft.Text("Cerrar Sesión de Staff", color="red", weight="bold")
                                            ]
                                        )
                                    ),

                                    ft.Container(height=30)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )