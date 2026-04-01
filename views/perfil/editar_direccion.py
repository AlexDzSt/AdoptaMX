import flet as ft
from config.theme import Colores, Componentes

def vista_editar_direccion(page: ft.Page):

    def input_form(hint, es_numero=False):
        return ft.TextField(
            hint_text=hint,
            border_radius=12,
            bgcolor=Colores.INPUT_BG,
            border_width=0,
            content_padding=15,
            text_size=15,
            keyboard_type=ft.KeyboardType.NUMBER if es_numero else ft.KeyboardType.TEXT
        )

    fila_num_cp = ft.Row(
        spacing=10,
        controls=[
            ft.Container(expand=True, content=input_form("Número")),
            ft.Container(expand=True, content=input_form("C.P.", es_numero=True))
        ]
    )

    def guardar_direccion(e):
        print("Guardando dirección en la BD...")
        page.snack_bar = ft.SnackBar(ft.Text("Dirección actualizada correctamente"), bgcolor="green")
        page.snack_bar.open = True
        Componentes.navegar(page, "/perfil")

    return ft.View(
        route="/editar_direccion",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=3),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment="center",
                    controls=[
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/perfil")),

                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 0, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=15,
                                controls=[
                                    ft.Text("Mi dirección", size=28, weight="bold", color=Colores.TEXTO_PRIMARIO),

                                    # Formulario
                                    input_form("Calle"),
                                    fila_num_cp,
                                    input_form("Colonia"),
                                    input_form("Alcaldía/Municipio"),
                                    input_form("Ciudad"),

                                    ft.Container(height=20),

                                    Componentes.boton_principal("Guardar", guardar_direccion)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )