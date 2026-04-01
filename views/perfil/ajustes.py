import flet as ft
from config.theme import Colores, Estilos, Componentes

def vista_ajustes(page: ft.Page):

    def cambiar_tema(e):
        page.theme_mode = ft.ThemeMode.DARK if e.control.value else ft.ThemeMode.LIGHT
        page.update()

    def alternar_notificaciones(e):
        estado = "activadas" if e.control.value else "desactivadas"
        page.snack_bar = ft.SnackBar(ft.Text(f"Notificaciones {estado}"), bgcolor=Colores.PRIMARIO)
        page.snack_bar.open = True
        page.update()

    header = ft.Row(
        alignment=ft.MainAxisAlignment.START,
        spacing=15,
        controls=[
            ft.IconButton(
                icon=ft.Icons.ARROW_BACK_IOS_NEW,
                icon_color=Colores.TEXTO_PRIMARIO,
                on_click=lambda _: Componentes.navegar(page, "/perfil")
            ),
            ft.Text("Ajustes", size=24, weight="bold", color=Colores.TEXTO_PRIMARIO)
        ]
    )

    seccion_apariencia = ft.Column(
        spacing=0,
        controls=[
            ft.Container(
                padding=ft.Padding(10, 20, 10, 5),
                content=ft.Text("APARIENCIA", size=13, weight="bold", color=Colores.GRIS_MEDIO)
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.DARK_MODE, color=Colores.PRIMARIO),
                title=ft.Text("Modo Oscuro", style=Estilos.texto_regular()),
                subtitle=ft.Text("Cambia el fondo a colores oscuros", size=12, color=Colores.TEXTO_SECUNDARIO),
                trailing=ft.Switch(
                    value=page.theme_mode == ft.ThemeMode.DARK,
                    on_change=cambiar_tema,
                    active_color=Colores.PRIMARIO
                )
            ),
        ]
    )

    seccion_notificaciones = ft.Column(
        spacing=0,
        controls=[
            ft.Container(
                padding=ft.Padding(10, 20, 10, 5),
                content=ft.Text("NOTIFICACIONES", size=13, weight="bold", color=Colores.GRIS_MEDIO)
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.NOTIFICATIONS_ACTIVE, color=Colores.PRIMARIO),
                title=ft.Text("Notificaciones Push", style=Estilos.texto_regular()),
                subtitle=ft.Text("Avisos de nuevas mascotas", size=12, color=Colores.TEXTO_SECUNDARIO),
                trailing=ft.Switch(value=True, on_change=alternar_notificaciones, active_color=Colores.PRIMARIO)
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.EMAIL, color=Colores.PRIMARIO),
                title=ft.Text("Correos del Refugio", style=Estilos.texto_regular()),
                trailing=ft.Switch(value=False, on_change=alternar_notificaciones, active_color=Colores.PRIMARIO)
            ),
        ]
    )

    seccion_cuenta = ft.Column(
        spacing=0,
        controls=[
            ft.Container(
                padding=ft.Padding(10, 20, 10, 5),
                content=ft.Text("CUENTA", size=13, weight="bold", color=Colores.GRIS_MEDIO)
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.LOCK, color=Colores.TEXTO_PRIMARIO),
                title=ft.Text("Cambiar Contraseña", style=Estilos.texto_regular()),
                trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT),
                on_click=lambda _: print("Ir a cambiar contraseña")
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.DELETE_FOREVER, color="red"),
                title=ft.Text("Eliminar Cuenta", color="red", weight="bold"),
                on_click=lambda _: print("Modal de confirmación para eliminar cuenta")
            ),
        ]
    )

    return ft.View(
        route="/ajustes",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.Container(padding=ft.Padding(20, 10, 20, 10), content=header),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(10, 0, 10, 0),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                controls=[
                                    seccion_apariencia,
                                    ft.Divider(height=1, color=Colores.GRIS_CLARO),
                                    seccion_notificaciones,
                                    ft.Divider(height=1, color=Colores.GRIS_CLARO),
                                    seccion_cuenta,
                                    ft.Container(height=30)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )