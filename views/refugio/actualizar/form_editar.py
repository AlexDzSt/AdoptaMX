import flet as ft
from config.theme import Colores, Componentes, Fuentes # 🌟 ¡Agregamos Fuentes a la importación!

def vista_form_editar(page: ft.Page):
    mascota = getattr(page, "mascota_editar", None)

    if not mascota:
        Componentes.navegar(page, "/editar_mascota")
        return ft.View(route="/form_editar")

    estilo_texto = ft.TextStyle(font_family=Fuentes.REGULAR, color=Colores.TEXTO_PRIMARIO)
    estilo_label = ft.TextStyle(font_family=Fuentes.NEGRILLA, color=Colores.TEXTO_SECUNDARIO)

    txt_nombre = ft.TextField(
        label="Nombre", value=mascota.get('nombre', ''),
        bgcolor=Colores.INPUT_BG, border_radius=10,
        text_style=estilo_texto, label_style=estilo_label
    )
    dd_especie = ft.Dropdown(
        label="Especie", value=mascota.get('especie', ''),
        options=[ft.dropdown.Option("Perro"), ft.dropdown.Option("Gato"), ft.dropdown.Option("Otros")],
        bgcolor=Colores.INPUT_BG, border_radius=10,
        text_style=estilo_texto, label_style=estilo_label
    )
    txt_raza = ft.TextField(
        label="Raza", value=mascota.get('raza', ''),
        bgcolor=Colores.INPUT_BG, border_radius=10,
        text_style=estilo_texto, label_style=estilo_label
    )
    txt_edad = ft.TextField(
        label="Edad", value=str(mascota.get('edad', '')),
        bgcolor=Colores.INPUT_BG, border_radius=10,
        text_style=estilo_texto, label_style=estilo_label
    )
    txt_descripcion = ft.TextField(
        label="Historia", value=mascota.get('descripcion', ''),
        multiline=True, min_lines=3,
        bgcolor=Colores.INPUT_BG, border_radius=10,
        text_style=estilo_texto, label_style=estilo_label
    )

    def guardar_cambios(e):
        print(f"✅ ¡Listo para guardar los cambios de {txt_nombre.value} en la Base de Datos!")
        Componentes.navegar(page, "/editar_mascota")

    imagen_centrada = ft.Container(
        content=ft.Image(src=mascota.get('foto', 'placeholder.png'), width=120, height=120, fit="cover", border_radius=60),
        alignment=ft.Alignment(0,0), # ¡Esto hace la magia de centrarla!
        margin=ft.margin.only(bottom=10)
    )

    return ft.View(
        route="/form_editar",
        bgcolor="white",
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=0,
                    controls=[
                        # HEADER
                        ft.Container(
                            padding=ft.Padding(10, 10, 20, 10),
                            content=ft.Row([
                                ft.IconButton(ft.Icons.ARROW_BACK_IOS, icon_color=Colores.TEXTO_PRIMARIO, on_click=lambda _: Componentes.navegar(page, "/editar_mascota")),
                                # 🌟 Título con tu fuente CHOCHA o NEGRILLA
                                ft.Text("Editar Mascota", size=22, font_family=Fuentes.CHOCHA, color=Colores.TEXTO_PRIMARIO)
                            ])
                        ),
                        # FORMULARIO SCROLLEABLE
                        ft.Container(
                            expand=True,
                            padding=20,
                            content=ft.Column(
                                expand=True,
                                scroll=ft.ScrollMode.AUTO,
                                spacing=15,
                                controls=[
                                    imagen_centrada,
                                    txt_nombre,
                                    dd_especie,
                                    txt_raza,
                                    txt_edad,
                                    txt_descripcion,
                                    ft.Container(height=20),
                                    ft.ElevatedButton(
                                        content=ft.Text("Guardar Cambios", size=16, font_family=Fuentes.NEGRILLA, color="white"),
                                        bgcolor=Colores.PRIMARIO,
                                        width=float('inf'),
                                        height=50,
                                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                                        on_click=guardar_cambios
                                    ),
                                    ft.Container(height=40)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )