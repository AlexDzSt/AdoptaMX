import flet as ft
from db import get_db_connection
from config.theme import Colores, Componentes

def vista_editar_perfil(page: ft.Page):

    if not hasattr(page, "session_user_id"):
        page.go("/login_email")
        return ft.View(route="/editar_perfil")

    user_id = page.session_user_id


    def crear_input(placeholder, ancho=None):
        return ft.TextField(
            hint_text=placeholder,
            bgcolor=Colores.INPUT_BG,
            border_radius=12,
            border=ft.InputBorder.NONE,
            content_padding=15,
            width=ancho,
            expand=True if not ancho else False
        )

    # Instanciamos los controles visuales
    in_nombre = crear_input("Nombre")
    in_paterno = crear_input("Apellido paterno")
    in_materno = crear_input("Apellido materno")
    in_edad = crear_input("Edad")
    in_codigo = crear_input("+52", ancho=80)
    in_telefono = crear_input("Número de teléfono")
    in_ocupacion = crear_input("Ocupación")

    in_estado = ft.Dropdown(
        hint_text="Estado civil",
        bgcolor=Colores.INPUT_BG,
        border_radius=12,
        border=ft.InputBorder.NONE,
        content_padding=15,
        options=[
            ft.dropdown.Option("Soltero/a"),
            ft.dropdown.Option("Casado/a"),
            ft.dropdown.Option("Unión libre"),
            ft.dropdown.Option("Divorciado/a"),
            ft.dropdown.Option("Viudo/a")
        ]
    )

    conexion = get_db_connection()
    if conexion:
        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            usuario = cursor.fetchone()

            if usuario:
                in_nombre.value = usuario.get('nombre', '') or ''
                in_paterno.value = usuario.get('paterno', '') or ''
                in_materno.value = usuario.get('materno', '') or ''
                in_edad.value = str(usuario.get('age', '')) if usuario.get('age') else ''
                in_codigo.value = usuario.get('phone_code', '') or ''
                in_telefono.value = usuario.get('phone_number', '') or ''
                in_ocupacion.value = usuario.get('ocupacion', '') or ''
                in_estado.value = usuario.get('estado')
        except Exception as e:
            print(f"Error al cargar datos: {e}")
        finally:
            cursor.close()
            conexion.close()

    def guardar_cambios(e):
        val_nombre = in_nombre.value.strip()
        val_paterno = in_paterno.value.strip()
        val_materno = in_materno.value.strip()
        val_edad = in_edad.value.strip()
        val_codigo = in_codigo.value.strip()
        val_telefono = in_telefono.value.strip()
        val_ocupacion = in_ocupacion.value.strip()
        val_estado = in_estado.value

        if not val_nombre:
            page.snack_bar = ft.SnackBar(ft.Text("El nombre es obligatorio"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        edad_num = int(val_edad) if val_edad.isdigit() else None

        conexion_update = get_db_connection()
        if conexion_update:
            try:
                cursor_update = conexion_update.cursor()
                sql = """
                    UPDATE users
                    SET nombre = %s, paterno = %s, materno = %s, age = %s,
                        phone_code = %s, phone_number = %s, ocupacion = %s, estado = %s
                    WHERE user_id = %s
                """
                valores = (
                    val_nombre, val_paterno, val_materno, edad_num,
                    val_codigo, val_telefono, val_ocupacion, val_estado, user_id
                )

                cursor_update.execute(sql, valores)
                conexion_update.commit()

                page.session_user_name = val_nombre

                page.snack_bar = ft.SnackBar(ft.Text("¡Datos actualizados correctamente!"), bgcolor="green")
                page.snack_bar.open = True

                Componentes.navegar(page, "/perfil")

            except Exception as err:
                print(f"Error al actualizar: {err}")
                page.snack_bar = ft.SnackBar(ft.Text("Error al guardar en la base de datos"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            finally:
                cursor_update.close()
                conexion_update.close()

    foto_perfil = ft.Stack(
        controls=[
            ft.CircleAvatar(
                radius=45,
                content=ft.Icon(ft.Icons.PERSON, size=40, color=Colores.TEXTO_SECUNDARIO),
                bgcolor=Colores.INPUT_BG
            ),
            ft.Container(
                content=ft.Icon(ft.Icons.CAMERA_ALT, size=14, color="black"),
                bgcolor="white",
                border_radius=15,
                width=28,
                height=28,
                alignment=ft.Alignment(0, 0),
                bottom=0,
                right=0,
                border=ft.Border.all(2, "white")
            )
        ]
    )

    return ft.View(
        route="/editar_usuario",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/perfil")),

                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 0, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=15,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[

                                    ft.Container(content=foto_perfil, padding=ft.Padding(0, 10, 0, 20)),

                                    in_nombre,
                                    in_paterno,
                                    in_materno,
                                    in_edad,

                                    ft.Row(
                                        spacing=10,
                                        controls=[in_codigo, in_telefono]
                                    ),

                                    in_ocupacion,
                                    in_estado,

                                    ft.Container(height=10),
                                    Componentes.boton_principal("Guardar cambios", guardar_cambios)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )