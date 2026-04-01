import flet as ft
import hashlib
import mysql.connector
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes

def vista_registro_empleado(page: ft.Page):

    input_nombre_ui = Componentes.input_con_etiqueta("Nombre Completo", "Ej. Juan Pérez")
    input_email_ui = Componentes.input_con_etiqueta("Correo Institucional", "ejemplo@refugio.com")
    input_empleado_ui = Componentes.input_con_etiqueta("Número de Empleado", "Ej. EMP-002")
    input_pass_ui = Componentes.input_con_etiqueta("Contraseña", "Crea una contraseña", es_password=True)

    dropdown_refugio = ft.Dropdown(
        hint_text="Selecciona el refugio donde trabajas",
        options=[
            ft.dropdown.Option(key="1", text="Refugio Patitas Felices"),
            ft.dropdown.Option(key="2", text="Adopta un Amigo AC"),
            ft.dropdown.Option(key="3", text="Huellas de Esperanza"),
            ft.dropdown.Option(key="4", text="Refugio El Buen Perro"),
            ft.dropdown.Option(key="5", text="Santuario Peludo")
        ],
        bgcolor=Colores.INPUT_BG,
        border_radius=12,
        border=ft.InputBorder.NONE,
        content_padding=15
    )

    def registrar_staff(e):
        nombre_val = input_nombre_ui.controls[1].value.strip()
        email_val = input_email_ui.controls[1].value.strip()
        empleado_val = input_empleado_ui.controls[1].value.strip()
        pass_val = input_pass_ui.controls[1].value.strip()
        refugio_id = dropdown_refugio.value

        # Validación
        if not nombre_val or not email_val or not empleado_val or not pass_val or not refugio_id:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor llena todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        # Encriptamos la contraseña
        password_hash = hashlib.sha256(pass_val.encode()).hexdigest()

        conexion_insert = get_db_connection()
        if conexion_insert:
            try:
                cursor_insert = conexion_insert.cursor()
                sql = """
                    INSERT INTO refugio_users (refugio_id, nombre, email, numero_empleado, password_hash)
                    VALUES (%s, %s, %s, %s, %s)
                """
                valores = (refugio_id, nombre_val, email_val, empleado_val, password_hash)

                cursor_insert.execute(sql, valores)
                conexion_insert.commit()

                page.snack_bar = ft.SnackBar(ft.Text("¡Empleado registrado exitosamente!"), bgcolor="green")
                page.snack_bar.open = True

                Componentes.navegar(page, "/login_refugio")

            except mysql.connector.IntegrityError:
                page.snack_bar = ft.SnackBar(ft.Text("Ese número de empleado o correo ya existe"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            except Exception as error:
                print(f"Error BD: {error}")
            finally:
                cursor_insert.close()
                conexion_insert.close()

    return ft.View(
        route="/registro_empleado",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment="center",
                    controls=[
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/login_refugio")),

                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 0, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=20,
                                horizontal_alignment="center",
                                controls=[
                                    # Títulos
                                    ft.Column(
                                        horizontal_alignment="center", spacing=5,
                                        controls=[
                                            ft.Text("Registro de Staff", style=Estilos.titulo_choncho(size=28)),
                                            ft.Text("Crea tu cuenta de empleado", style=Estilos.subtitulo(size=14))
                                        ]
                                    ),

                                    ft.Container(height=5),
                                    # Formulario
                                    input_nombre_ui,
                                    input_email_ui,
                                    input_empleado_ui,
                                    input_pass_ui,

                                    # 🌟 EL MENÚ DESPLEGABLE MÁS ABAJO 🌟
                                    dropdown_refugio,

                                    ft.Container(height=10),
                                    Componentes.boton_principal("Registrar Empleado", registrar_staff),
                                    ft.Container(height=10),

                                    # Link para volver
                                    ft.Column(
                                        horizontal_alignment="center", spacing=0,
                                        controls=[
                                            ft.Text("¿Ya tienes una cuenta?", color=Colores.GRIS_MEDIO),
                                            ft.TextButton(
                                                "Inicia sesión aquí",
                                                style=ft.ButtonStyle(color=Colores.PRIMARIO),
                                                on_click=lambda _: Componentes.navegar(page, "/login_refugio")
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