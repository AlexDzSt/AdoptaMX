import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes

def vista_opciones_ingreso(page: ft.Page):

    # --- ELEMENTOS VISUALES ---

    titulo = ft.Container(
        padding=ft.Padding(left=40, top=40, right=40, bottom=20), # Un poco más de aire arriba
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("¡Hola!", style=Estilos.subtitulo_bold(size=20, color=Colores.SECUNDARIO), text_align=ft.TextAlign.CENTER),
                ft.Text("Quiero entrar como:", style=Estilos.titulo_choncho(size=32), text_align=ft.TextAlign.CENTER)
        ])
    )

    imagen_mascotas = ft.Container(
        expand=True,
        alignment=ft.Alignment(0, 0), # Centro exacto
        content=ft.Image(
            src="perro-gato.png",
            fit="contain",
            width=366,
            height=243,
            # No forzamos el aspect_ratio aquí para evitar conflictos, fit="contain" hace el trabajo
        )
    )

    # --- BOTONES DE SELECCIÓN ---

    # 1. Botón Adoptante
    btn_adoptante = ft.Container(
        content=ft.Text("Soy Adoptante", size=16, font_family=Fuentes.NEGRILLA, color=Colores.PRIMARIO),
        alignment=ft.Alignment(0, 0),
        height=55,
        border=ft.Border.all(2, Colores.PRIMARIO),
        border_radius=12,
        # 🌟 CORRECCIÓN: Usamos tu navegador DRY libre de errores
        on_click=lambda _: Componentes.navegar(page, "/login_email"),
        ink=True,
        bgcolor=Colores.FONDO
    )

    # 2. Botón Refugiante
    btn_refugiante = ft.Container(
        content=ft.Text("Soy Refugio / Rescatista", size=16, font_family=Fuentes.NEGRILLA, color=Colores.FONDO),
        alignment=ft.Alignment(0, 0),
        height=55,
        bgcolor=Colores.PRIMARIO,
        border_radius=12,
        # 🌟 CORRECCIÓN: Usamos tu navegador DRY libre de errores
        on_click=lambda _: Componentes.navegar(page, "/login_refugio"),
        ink=True,
        shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0,5))
    )

    # --- CONSTRUCCIÓN DE LA VISTA ---
    return ft.View(
        route="/opciones",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER, # Centra todo a lo ancho
                    controls=[
                        # 1. Metemos el título
                        titulo,

                        # 2. Metemos la imagen
                        imagen_mascotas,

                        # 3. Metemos los botones en un contenedor inferior con Padding
                        ft.Container(
                            padding=ft.Padding(30, 20, 30, 40), # Espacio a los lados y abajo
                            content=ft.Column(
                                spacing=15, # Espacio entre el botón 1 y el botón 2
                                controls=[
                                    btn_adoptante,
                                    btn_refugiante
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )