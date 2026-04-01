import flet as ft
import hashlib
import mysql.connector
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes

def vista_login_email(page: ft.Page):

    input_correo_ui = Componentes.input_con_etiqueta("Correo electrónico", "Ingresa tu correo")
    input_pass_ui = Componentes.input_con_etiqueta("Contraseña", "Ingresa tu contraseña", es_password=True)

    def validar_datos(e):
        email_val = input_correo_ui.controls[1].value.strip()
        pass_val = input_pass_ui.controls[1].value.strip()

        if not email_val or not pass_val:
            page.snack_bar = ft.SnackBar(ft.Text("Ingresa tu correo y contraseña"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        password_hash = hashlib.sha256(pass_val.encode()).hexdigest()

        conexion = get_db_connection()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                # Buscamos que el correo y la contraseña encriptada coincidan exacto
                sql = "SELECT * FROM users WHERE email = %s AND password_hash = %s"
                cursor.execute(sql, (email_val, password_hash))
                usuario = cursor.fetchone()

                if usuario:
                    print(f"✅ Bienvenido {usuario['nombre']} (ID: {usuario['user_id']})")

                    page.session_user_id = {"user_id": usuario['user_id'], "nombre": usuario['nombre']}
                    page.session_user_name = usuario['nombre']  # Guardamos el nombre para mostrarlo en la app
                    page.snack_bar = ft.SnackBar(ft.Text(f"¡Hola de nuevo, {usuario['nombre']}!"), bgcolor="green")
                    page.snack_bar.open = True

                    Componentes.navegar(page, "/exito")
                else:
                    page.snack_bar = ft.SnackBar(ft.Text("Correo o contraseña incorrectos"), bgcolor="red")
                    page.snack_bar.open = True
                    page.update()

            except Exception as error:
                print(f"Error MySQL: {error}")
                page.snack_bar = ft.SnackBar(ft.Text("Error al conectar con la base de datos"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            finally:
                cursor.close()
                conexion.close()
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Sin conexión a la base de datos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()


    forgot_pass = ft.Container(
        alignment=ft.Alignment(1, 0),
        content=ft.TextButton("¿Olvidaste tu contraseña?", style=ft.ButtonStyle(color=Colores.TEXTO_SECUNDARIO))
    )

    register_text = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Text("¿No tienes cuenta?", color=Colores.TEXTO_SECUNDARIO),
            ft.TextButton("Regístrate", style=ft.ButtonStyle(color=Colores.PRIMARIO), on_click=lambda _: Componentes.navegar(page, "/registro"))
        ]
    )

    # --- RETORNO DE LA VISTA COMPLETA ---
    return ft.View(
        route="/login_email",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        # Header con logo
                        ft.Container(
                            padding=ft.Padding(0, 30, 0, 20),
                            alignment=ft.Alignment(0, 0),
                            content=Estilos.crear_logo()
                        ),
                        # Contenedor del formulario central
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 10, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=20,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        alignment=ft.Alignment(-1, 0),
                                        content=ft.Text("Iniciar sesión", size=28, weight=ft.FontWeight.W_900, color=Colores.TEXTO_PRIMARIO)
                                    ),
                                    input_correo_ui,
                                    input_pass_ui,
                                    forgot_pass,
                                    ft.Container(height=10),
                                    Componentes.boton_principal("Entrar", validar_datos),
                                    ft.Container(height=10),
                                    register_text
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )