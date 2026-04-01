import flet as ft
from config.theme import Colores, Estilos, Componentes

def vista_detalle_mascota(page: ft.Page):
    mascota = getattr(page, "mascota_actual", None)

    if not mascota:
        Componentes.navegar(page, "/feed")
        return ft.View(route="/detalle_mascota")

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.TextButton(
                content=ft.Row([ft.Icon(ft.Icons.ARROW_BACK_IOS, size=16, color=Colores.TEXTO_PRIMARIO), ft.Text("Atrás", size=16, color=Colores.TEXTO_PRIMARIO, weight="bold")]),
                on_click=lambda _: Componentes.navegar(page, "/feed")
            ),
            Estilos.crear_logo(),
            ft.IconButton(icon=ft.Icons.NOTIFICATIONS_OUTLINED, icon_color=Colores.TEXTO_PRIMARIO)
        ]
    )

    imagen_principal = ft.Image(
        src=mascota.get('foto', 'placeholder.png'),
        width=float('inf'),
        height=300,
        fit="cover"
    )

    contenido = ft.Container(
        padding=20,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Column(
                    spacing=5,
                    controls=[
                        ft.Text(mascota.get('nombre', 'Sin nombre'), size=28, weight="bold", color=Colores.TEXTO_PRIMARIO),
                        ft.Divider(color=Colores.GRIS_CLARO)
                    ]
                ),
                ft.Text("Descripción", size=18, weight="bold", color=Colores.TEXTO_PRIMARIO),
                ft.Row(
                    spacing=10,
                    controls=[
                        Componentes.item_info_detalle(ft.Icons.NUMBERS, "Edad", mascota.get('edad', 'N/A')),
                        Componentes.item_info_detalle("Raza.png", "Raza", mascota.get('raza', 'N/A'))
                    ]
                ),
                ft.Row(
                    spacing=10,
                    controls=[
                        Componentes.item_info_detalle("talla1.png", "Talla", mascota.get('tamano', 'N/A')),
                        Componentes.item_info_detalle("genero.png", "Género", mascota.get('genero', 'N/A'))
                    ]
                ),
                ft.Row(
                    spacing=10,
                    controls=[
                        Componentes.item_info_detalle("social.png", "Socialización", mascota.get('socializacion', 'N/A')),
                        Componentes.item_info_detalle("dependencia.png", "Independencia", mascota.get('independencia', 'N/A'))
                    ]
                ),
                ft.Divider(color=Colores.GRIS_CLARO),
                ft.Text("Historia", size=18, weight="bold", color=Colores.TEXTO_PRIMARIO),
                ft.Text(mascota.get('descripcion', 'Sin historia registrada.'), style=Estilos.texto_regular()),
                ft.Divider(color=Colores.GRIS_CLARO),
                ft.Text("Opinión del rescatista", size=18, weight="bold", color=Colores.TEXTO_PRIMARIO),
                ft.Text(mascota.get('opinion_rescatista', 'Sin opinión registrada.'), style=Estilos.texto_regular())
            ]
        )
    )

    return ft.View(
        route="/detalle_mascota",
        bgcolor="white",
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=0,
                    controls=[
                        ft.Column(
                            expand=True,
                            scroll=ft.ScrollMode.AUTO,
                            spacing=0,
                            controls=[
                                ft.Container(padding=ft.Padding(10, 5, 10, 5), content=header),
                                imagen_principal,
                                contenido,
                                ft.Container(height=20)
                            ]
                        ),
                        Componentes.barra_adopcion(on_adoptar=lambda: Componentes.navegar(page, "/proceso"))
                    ]
                )
            )
        ]
    )