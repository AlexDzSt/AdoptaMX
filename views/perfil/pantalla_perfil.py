import flet as ft
from db import get_db_connection
from config.theme import Colores, Componentes

def vista_perfil(page: ft.Page):

    if not hasattr(page, "session_user_id"):
        print("Bloqueo de seguridad: Redirigiendo al login...")
        page.go("/login_email")
        return ft.View(route="/perfil")

    raw_user_id = page.session_user_id

    if isinstance(raw_user_id, dict):
        user_id = raw_user_id.get("id") or raw_user_id.get("user_id") or 0
    else:
        user_id = raw_user_id

    try:
        user_id = int(user_id)
    except:
        user_id = 0

    nombre_completo = "Usuario"
    correo = "correo@ejemplo.com"
    telefono = "Agregar teléfono"

    conexion = get_db_connection()
    if conexion:
        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            usuario = cursor.fetchone()

            if usuario:
                paterno = usuario.get('paterno', '') or ''
                nombre_completo = f"{usuario['nombre']} {paterno}".strip()
                correo = usuario['email']
                telefono = usuario.get('phone_number') or "Agregar teléfono"

        except Exception as e:
            print(f"Error cargando el perfil: {e}")
        finally:
            cursor.close()
            conexion.close()

    def cerrar_sesion(e):
        if hasattr(page, "session_user_id"): delattr(page, "session_user_id")
        if hasattr(page, "session_user_name"): delattr(page, "session_user_name")
        page.snack_bar = ft.SnackBar(ft.Text("Sesión cerrada correctamente"), bgcolor="blue")
        page.snack_bar.open = True
        Componentes.navegar(page, "/login_email")

    return ft.View(
        route="/perfil",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=3),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(25, 10, 25, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=25,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text("Mi perfil", size=26, weight=ft.FontWeight.W_900, color=Colores.TEXTO_PRIMARIO),

                                    ft.Column(
                                        spacing=10,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Container(
                                                width=90, height=90, border_radius=45,
                                                bgcolor=Colores.INPUT_BG,
                                                alignment=ft.Alignment(0, 0),
                                                content=ft.Icon(ft.Icons.PERSON, size=40, color=Colores.PRIMARIO)
                                            ),
                                            ft.Text(str(nombre_completo), size=20, weight=ft.FontWeight.BOLD, color=Colores.TEXTO_PRIMARIO),
                                            ft.Text(str(correo), size=14, color=Colores.TEXTO_SECUNDARIO),
                                            ft.Text(str(telefono), size=14, color=Colores.TEXTO_SECUNDARIO),
                                        ]
                                    ),

                                    ft.Column(
                                        spacing=12,
                                        controls=[
                                            Componentes.boton_menu("Editar usuario", ft.Icons.PERSON, lambda _: Componentes.navegar(page, "/perfil_usuario")),
                                            Componentes.boton_menu("Mi dirección", ft.Icons.LOCATION_ON, lambda _: Componentes.navegar(page, "/editar_direccion")),
                                            Componentes.boton_menu("Mis documentos", ft.Icons.FOLDER, lambda _: Componentes.navegar(page, "/subir_documentos")),
                                            Componentes.boton_menu("Ajustes", ft.Icons.SETTINGS, lambda _: Componentes.navegar(page, "/ajustes")),
                                        ]
                                    ),

                                    ft.Container(height=10),
                                    ft.TextButton(
                                        "Cerrar Sesión",
                                        style=ft.ButtonStyle(color="red"),
                                        on_click=cerrar_sesion
                                    )
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )