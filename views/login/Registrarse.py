import flet as ft
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes
import mysql.connector
import hashlib # No olvides esta librería para encriptar

def vista_registro(page: ft.Page):

    # --- 1. REFERENCIAS A LOS INPUTS (Magia DRY) ---
    input_nombre_ui = Componentes.input_con_etiqueta("Nombre", "Ingresa tu nombre")
    input_apellido_ui = Componentes.input_con_etiqueta("Apellido", "Ingresa tu apellido")
    input_correo_ui = Componentes.input_con_etiqueta("Correo electrónico", "Ingresa tu correo")
    input_pass_ui = Componentes.input_con_etiqueta("Contraseña", "Crea una contraseña", es_password=True)

    # --- 2. LÓGICA DE REGISTRO ---
    def registrar_usuario(e):
        nombre = input_nombre_ui.controls[1].value.strip()
        paterno = input_apellido_ui.controls[1].value.strip()
        email = input_correo_ui.controls[1].value.strip()
        password = input_pass_ui.controls[1].value.strip()

        # 1. Validación básica
        if not nombre or not email or not password:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor, llena todos los campos obligatorios"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        password_hash = hashlib.sha256(password.encode()).hexdigest()

        conexion = get_db_connection()
        if conexion:
            try:
                cursor = conexion.cursor()
                sql = "INSERT INTO users (nombre, paterno, email, password_hash) VALUES (%s, %s, %s, %s)"
                valores = (nombre, paterno, email, password_hash)

                cursor.execute(sql, valores)
                conexion.commit()

                print(f"✅ Usuario {nombre} registrado exitosamente en MySQL.")

                # Notificamos al usuario y lo mandamos al login
                page.snack_bar = ft.SnackBar(ft.Text("¡Cuenta creada exitosamente!"), bgcolor="green")
                page.snack_bar.open = True

                Componentes.navegar(page, "/login_email")

            except mysql.connector.IntegrityError:
                # Si el correo ya existe en la BD
                page.snack_bar = ft.SnackBar(ft.Text("Ese correo ya está registrado"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            except Exception as err:
                print(f"Error al registrar: {err}")
                page.snack_bar = ft.SnackBar(ft.Text("Error interno del servidor"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            finally:
                cursor.close()
                conexion.close()
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Error de conexión a la base de datos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    # --- 3. DISEÑO DE LA VISTA ---

    # Texto inferior de "Ya tienes cuenta"
    login_text = ft.Row(
        alignment="center",
        controls=[
            ft.Text("¿Ya tienes cuenta?", color=Colores.TEXTO_SECUNDARIO),
            ft.TextButton("Inicia sesión", style=ft.ButtonStyle(color=Colores.PRIMARIO), on_click=lambda _: Componentes.navegar(page, "/login_email"))
        ]
    )

    # --- RETORNO DE LA VISTA COMPLETA ---
    return ft.View(
        route="/registro",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/opciones")),
                        # Contenedor del formulario
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 0, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=20,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        alignment=ft.Alignment(-1, 0),
                                        content=ft.Text("Crear cuenta", size=28, weight=ft.FontWeight.W_900, color=Colores.TEXTO_PRIMARIO)
                                    ),
                                    input_nombre_ui,
                                    input_apellido_ui,
                                    input_correo_ui,
                                    input_pass_ui,
                                    ft.Container(height=10),
                                    # Pasamos la función de registro al botón directamente
                                    Componentes.boton_principal("Registrarme", registrar_usuario),
                                    ft.Container(height=10),
                                    login_text
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )