import flet as ft
import hashlib
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes

def vista_login_refugio(page: ft.Page):

    # --- 1. REFERENCIAS A LOS INPUTS ---
    input_email_ui = Componentes.input_con_etiqueta("Correo Institucional", "ejemplo@refugio.com")
    input_empleado_ui = Componentes.input_con_etiqueta("Número de Empleado", "Ej. EMP-001")
    input_pass_ui = Componentes.input_con_etiqueta("Contraseña", "Ingresa tu contraseña", es_password=True)

    # --- 2. LÓGICA DE VALIDACIÓN ---
    def validar_datos(e):
        email_val = input_email_ui.controls[1].value.strip()
        empleado_val = input_empleado_ui.controls[1].value.strip()
        pass_val = input_pass_ui.controls[1].value.strip()

        if not email_val or not empleado_val or not pass_val:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor llena todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        # 🌟 Encriptamos lo que escribió para buscarlo en la BD
        password_hash = hashlib.sha256(pass_val.encode()).hexdigest()

        conexion = get_db_connection()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                # Buscamos en la nueva tabla usando los 3 datos
                sql = "SELECT * FROM refugio_users WHERE email = %s AND numero_empleado = %s AND password_hash = %s"
                cursor.execute(sql, (email_val, empleado_val, password_hash))
                usuario = cursor.fetchone()

                if usuario:
                    print(f"✅ Staff conectado: {usuario['nombre']} (Refugio ID: {usuario['refugio_id']})")

                    # 🌟 SESIÓN CUSTOM: Guardamos sus datos en la memoria de la app
                    page.session_staff_id = usuario['staff_id']
                    page.session_refugio_id = usuario['refugio_id']
                    page.session_staff_name = usuario['nombre']

                    page.snack_bar = ft.SnackBar(ft.Text(f"¡Bienvenido al panel, {usuario['nombre']}!"), bgcolor="green")
                    page.snack_bar.open = True

                    # Lo mandamos directo al dashboard del refugio
                    Componentes.navegar(page, "/home_refugio")
                else:
                    page.snack_bar = ft.SnackBar(ft.Text("Credenciales incorrectas"), bgcolor="red")
                    page.snack_bar.open = True
                    page.update()

            except Exception as error:
                print(f"Error BD: {error}")
                page.snack_bar = ft.SnackBar(ft.Text("Error interno del servidor"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            finally:
                cursor.close()
                conexion.close()
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Sin conexión a la base de datos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    # --- 3. ENSAMBLAJE DE LA VISTA ---
    return ft.View(
        route="/login_refugio",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment="center",
                    controls=[
                        # Cabecera
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/opciones")),

                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 10, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=20,
                                horizontal_alignment="center",
                                controls=[
                                    # Títulos
                                    ft.Column(
                                        horizontal_alignment="center", spacing=5,
                                        controls=[
                                            ft.Text("Acceso Refugio", style=Estilos.titulo_choncho(size=28)),
                                            ft.Text("Ingresa tus credenciales de staff", style=Estilos.subtitulo(size=14))
                                        ]
                                    ),

                                    # Formulario
                                    input_email_ui,
                                    input_empleado_ui,
                                    input_pass_ui,

                                    ft.Container(height=10),
                                    Componentes.boton_principal("Iniciar Sesión", validar_datos),
                                    ft.Container(height=10),

                                    # Link Inferior: Ahora manda al registro
                                    ft.Column(
                                        horizontal_alignment="center", spacing=0,
                                        controls=[
                                            ft.Text("¿Eres staff nuevo y no tienes cuenta?", color=Colores.GRIS_MEDIO),
                                            ft.TextButton(
                                                "Regístrate aquí",
                                                style=ft.ButtonStyle(color=Colores.PRIMARIO),
                                                on_click=lambda _: Componentes.navegar(page, "/registro_empleado")
                                            )
                                        ]
                                    )
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )