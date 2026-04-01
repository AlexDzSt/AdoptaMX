import flet as ft

class Colores:
    PRIMARIO = "#001a35"
    SECUNDARIO = "#ffb700"
    FONDO = "#FFFFFF"
    TEXTO_PRIMARIO = "#1a1a1a"
    TEXTO_SECUNDARIO = "#666666"
    INPUT_BG = "#f5f5f5"
    FONDO_PANTALLA = "#f8f8f8"
    GRIS_CLARO = "#eeeeee"
    GRIS_MEDIO = "#9e9e9e"
    ICONO_INACTIVO = "#cccccc"
    SOMBRA_ACTIVA = "#33001a35"
    SOMBRA_TARJETA = "#0D000000"

class Fuentes:
    CHOCHA = "Poppins-Black"
    NEGRILLA = "Poppins-Bold"
    REGULAR = "Poppins-Regular"

def aplicar_configuracion_global(page: ft.Page):
    page.window_width = 375
    page.window_height = 812
    page.window_resizable = False
    page.bgcolor = Colores.PRIMARIO
    page.title = "AdoptaMX"
    page.fonts = {
        Fuentes.CHOCHA: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Black.ttf",
        Fuentes.NEGRILLA: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Bold.ttf",
        Fuentes.REGULAR: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Regular.ttf",
    }
    page.theme = ft.Theme(font_family=Fuentes.NEGRILLA, visual_density=ft.VisualDensity.COMFORTABLE)

class Estilos:
    @staticmethod
    def titulo_choncho(size=32, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.W_900, font_family=Fuentes.CHOCHA, color=color, letter_spacing=-1.2)

    @staticmethod
    def subtitulo_bold(size=18, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.BOLD, font_family=Fuentes.NEGRILLA, color=color)

    @staticmethod
    def texto_regular(size=14, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.NORMAL, font_family=Fuentes.REGULAR, color=color)

    @staticmethod
    def crear_logo():
        return ft.Text(
            spans=[
                ft.TextSpan("Adopta", Estilos.titulo_choncho(size=28, color=Colores.PRIMARIO)),
                ft.TextSpan("MX", Estilos.titulo_choncho(size=28, color=Colores.SECUNDARIO)),
            ]
        )

    @staticmethod
    def subtitulo(size=16, color=Colores.GRIS_MEDIO):
        """Texto gris para descripciones debajo de títulos"""
        return ft.TextStyle(
            size=size,
            weight=ft.FontWeight.NORMAL,
            color=color,
            font_family=Fuentes.REGULAR
        )

    @staticmethod
    def texto_negrita(size=14, color=Colores.TEXTO_PRIMARIO):
        """Texto resaltado para etiquetas de formularios"""
        return ft.TextStyle(
            size=size,
            weight=ft.FontWeight.BOLD,
            color=color,
            font_family=Fuentes.REGULAR
        )

class Componentes:

    @staticmethod
    def header_staff(page: ft.Page):
        """Header con logo y campana de notificaciones compatible con todas las versiones"""
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                Estilos.crear_logo(),
                ft.Container(
                    content=ft.Image(
                        src="Notification.svg",
                        width=26,
                        height=26,
                        color=Colores.TEXTO_PRIMARIO
                    ),
                    padding=5,
                    border_radius=25,
                    ink=True,
                    on_click=lambda _: print("Abriendo notificaciones...")
                )
            ]
        )

    @staticmethod
    def buscador(hint: str, al_buscar):
        """Input de búsqueda redondeado reutilizable"""
        return ft.TextField(
            hint_text=hint,
            prefix_icon=ft.Icons.SEARCH,
            bgcolor=Colores.INPUT_BG,
            border_radius=30,
            border_width=0,
            content_padding=15,
            on_submit=lambda e: al_buscar(e.control.value)
        )

    @staticmethod
    def inventario(mascota, al_editar):
        imagen_url = mascota.get('foto', "")
        if not imagen_url: imagen_url = "placeholder.png"

        return ft.Container(
            bgcolor=Colores.INPUT_BG,
            border_radius=15,
            border=ft.Border.all(1, Colores.GRIS_CLARO),
            padding=10,
            on_click=lambda _: al_editar(mascota),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=15,
                        controls=[
                            ft.Image(
                                src=imagen_url,
                                width=80,
                                height=80,
                                fit="cover",
                                border_radius=10
                            ),
                            ft.Column(
                                spacing=5,
                                controls=[
                                    ft.Text(mascota.get('nombre', 'Sin nombre'), size=18, weight="bold", color=Colores.TEXTO_PRIMARIO),
                                    ft.Text(f"{mascota.get('especie', '')} • {mascota.get('raza', '')}", size=12, color=Colores.TEXTO_SECUNDARIO),
                                    ft.Text(f"Edad: {mascota.get('edad', '')}", size=12, color=Colores.TEXTO_SECUNDARIO),
                                ]
                            )
                        ]
                    ),
                    ft.Container(
                        padding=10,
                        bgcolor="#E8F0FE",
                        border_radius=10,
                        content=ft.Icon(ft.Icons.EDIT, color=Colores.PRIMARIO, size=20)
                    )
                ]
            )
        )

    @staticmethod
    def placeholder_vacio(mensaje: str, icon_src: str = "cajavacia.svg"):
        """Pantalla de estado vacío"""
        return ft.Container(
            padding=40,
            alignment=ft.Alignment(0, 0),
            content=ft.Column(
                horizontal_alignment="center",
                controls=[
                    ft.Image(src=icon_src, width=100, opacity=0.5),
                    ft.Text(mensaje, color=Colores.TEXTO_SECUNDARIO, text_align="center")
                ]
            )
        )

    @staticmethod
    def barra_navegacion_refugio(page: ft.Page, index_actual: int):
        def cambiar_pestana(e):
            index = e.control.selected_index
            if index == 0:
                Componentes.navegar(page, "/home_refugio")
            elif index == 1:
                Componentes.navegar(page, "/agregar_mascota")
            elif index == 2:
                Componentes.navegar(page, "/editar_mascota")
            elif index == 3:
                Componentes.navegar(page, "/perfil_refugio")

        return ft.NavigationBar(
            selected_index=index_actual,
            on_change=cambiar_pestana,
            bgcolor=Colores.FONDO,
            indicator_color=Colores.GRIS_CLARO,
            destinations=[
                ft.NavigationBarDestination(
                    icon=ft.Image(src="home-2.svg", width=24, height=24, color=Colores.GRIS_MEDIO)

                ),
                ft.NavigationBarDestination(
                    icon=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, width=24, height=24, color=Colores.PRIMARIO)
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icon(ft.Icons.SYNC, width=24, height=24, color=Colores.PRIMARIO)
                ),
                ft.NavigationBarDestination(
                    icon=ft.Image(src="Profile.svg", width=24, height=24, color=Colores.PRIMARIO)
                ),
            ]
        )


    @staticmethod
    def tarjeta_solicitud(nombre: str, edad: int, ocupacion: str, motivo: str, accion):
        """Tarjeta para la bandeja de entrada de solicitudes del refugio"""
        return ft.Container(
            padding=15,
            bgcolor="white",
            border_radius=16,
            border=ft.Border.all(1, Colores.INPUT_BG),
            shadow=ft.BoxShadow(blur_radius=10, color="#0A000000"),
            ink=True,
            on_click=accion,
            content=ft.Row(
                spacing=15,
                vertical_alignment=ft.CrossAxisAlignment.START,
                controls=[
                    ft.CircleAvatar(
                        radius=28,
                        bgcolor=Colores.INPUT_BG,
                        content=ft.Icon(ft.Icons.PERSON, color=Colores.TEXTO_SECUNDARIO, size=30)
                    ),
                    ft.Column(
                        spacing=4,
                        expand=True,
                        controls=[
                            ft.Text(nombre, weight=ft.FontWeight.W_800, size=16, color=Colores.TEXTO_PRIMARIO),
                            ft.Text(f"Edad: {edad} años", size=13, color=Colores.TEXTO_SECUNDARIO),
                            ft.Text(f"Ocupación: {ocupacion}", size=13, color=Colores.TEXTO_SECUNDARIO),
                            ft.Container(height=2),
                            ft.Text(
                                f"Motivo: \"{motivo}\"",
                                size=13,
                                color=Colores.PRIMARIO,
                                italic=True,
                                max_lines=2,
                                overflow=ft.TextOverflow.ELLIPSIS
                            ),
                        ]
                    )
                ]
            )
        )

    @staticmethod
    def input_con_etiqueta(etiqueta: str, hint: str, es_password: bool = False):
        return ft.Column(
            spacing=5,
            controls=[
                ft.Text(etiqueta, size=14, weight=ft.FontWeight.BOLD, color=Colores.TEXTO_PRIMARIO),
                ft.TextField(
                    hint_text=hint,
                    password=es_password,
                    can_reveal_password=es_password,
                    border_radius=12,
                    bgcolor=Colores.INPUT_BG,
                    border_width=0,
                    text_size=15,
                    content_padding=15,
                    expand=True
                )
            ]
        )

    @staticmethod
    def header_logo_atras(on_back):
        """Header reutilizable con botón atrás a la izquierda y logo centrado"""
        return ft.Container(
            padding=ft.Padding(10, 10, 10, 10),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK_IOS_NEW,
                        icon_color=Colores.TEXTO_PRIMARIO,
                        icon_size=20,
                        on_click=on_back
                    ),
                    ft.Container(expand=True),
                    Estilos.crear_logo(),
                    ft.Container(expand=True)
                ]
            )
        )

    @staticmethod
    def badge_estado(texto: str, color_punto: str = "#2ECC71"):

        return ft.Container(
            bgcolor=Colores.INPUT_BG,
            padding=ft.Padding(10, 4, 10, 4),
            border_radius=6,
            border=ft.Border.all(1, "#cccccc"),
            content=ft.Row(
                spacing=5,
                controls=[
                    ft.Container(width=6, height=6, border_radius=3, bgcolor=color_punto),
                    ft.Text(texto, size=12, weight="bold", color=Colores.TEXTO_PRIMARIO)
                ]
            )
        )

    @staticmethod
    def fila_detalle(etiqueta: str, valor_o_control):
        control_derecho = ft.Text(valor_o_control, color=Colores.TEXTO_SECUNDARIO, size=13, text_align="right") if isinstance(valor_o_control, str) else valor_o_control

        return ft.Row(
            alignment="spaceBetween",
            controls=[
                ft.Text(etiqueta, weight="bold", size=13, color=Colores.TEXTO_PRIMARIO),
                control_derecho
            ]
        )


    @staticmethod
    def boton_principal(texto: str, on_click):
        return ft.Container(
            width=325,
            padding=15,
            bgcolor=Colores.PRIMARIO,
            border_radius=12,
            alignment=ft.Alignment(0, 0), # Centrado absoluto
            ink=True,
            on_click=on_click,
            content=ft.Text(texto, color="white", weight=ft.FontWeight.BOLD, size=16)
        )

    @staticmethod
    def vista_onboarding(page: ft.Page, ruta_actual: str, imagen_src: str, titulo: str, ruta_siguiente: str):

        # 1. La imagen (Diagonal /, Medidas fijas y Alignment numérico)
        image_container = ft.Container(
            expand=True,
            alignment=ft.Alignment(0, 0), # <-- CENTRO SEGURO
            content=ft.Image(
                src=f"/{imagen_src}",     # <-- LA DIAGONAL MÁGICA PARA IOS
                width=300,
                height=300,
                fit="contain"             # <-- STRING SEGURO
            )
        )

        # 2. Botón Siguiente
        btn_siguiente = ft.Container(
            width=325,
            padding=20,
            bgcolor=Colores.PRIMARIO,
            border_radius=16,
            alignment=ft.Alignment(0, 0), # <-- CENTRO SEGURO
            ink=True,
            on_click=lambda _: Componentes.navegar(page, ruta_siguiente),
            content=ft.Row(
                alignment="center",       # <-- STRING SEGURO
                spacing=12,
                controls=[
                    ft.Text("Siguiente", size=17, weight="bold", color="white"),
                    ft.Icon(ft.Icons.ARROW_FORWARD, color="white", size=20)
                ]
            )
        )

        # 3. Área de texto inferior
        bottom_area = ft.Container(
            padding=ft.Padding(25, 20, 25, 40),
            bgcolor=Colores.FONDO,
            width=375,
            content=ft.Column(
                horizontal_alignment="center", # <-- STRING SEGURO
                spacing=0,
                controls=[
                    ft.Text(titulo, style=Estilos.titulo_choncho(size=34), text_align="center"),
                    ft.Container(height=40),
                    btn_siguiente
                ]
            )
        )

        # 4. Retornamos la vista protegida con SafeArea
        return ft.View(
            route=ruta_actual,
            bgcolor=Colores.FONDO,
            padding=0,
            controls=[
                ft.SafeArea(
                    expand=True,
                    content=ft.Column(
                        expand=True,
                        horizontal_alignment="center", # <-- STRING SEGURO
                        spacing=0,
                        controls=[
                            image_container,
                            bottom_area
                        ]
                    )
                )
            ]
        )

    @staticmethod
    def header_chat(nombre, avatar_src, on_back): # <-- Aquí definimos on_back
        return ft.Container(
            padding=ft.Padding(10, 10, 10, 10),
            bgcolor=Colores.FONDO,
            border=ft.Border(bottom=ft.BorderSide(1, Colores.GRIS_CLARO)),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=15,
                        controls=[
                            ft.IconButton(icon=ft.Icons.ARROW_BACK_IOS_NEW, icon_color=Colores.TEXTO_PRIMARIO, icon_size=20, on_click=on_back),
                            ft.CircleAvatar(foreground_image_src=avatar_src, radius=20),
                            ft.Text(nombre, style=Estilos.subtitulo_bold(size=18))
                        ]
                    ),
                    ft.IconButton(icon=ft.Icons.MORE_VERT, icon_color=Colores.TEXTO_PRIMARIO)
                ]
            )
        )

    @staticmethod
    def burbuja_chat(mensaje, es_mio, avatar_src):
        bg_color = Colores.PRIMARIO if es_mio else Colores.GRIS_CLARO
        text_color = "white" if es_mio else Colores.TEXTO_PRIMARIO
        alineacion = ft.MainAxisAlignment.END if es_mio else ft.MainAxisAlignment.START

        burbuja_texto = ft.Container(
            content=ft.Text(mensaje, color=text_color, size=15),
            bgcolor=bg_color,
            padding=ft.Padding(15, 10, 15, 10),
            border_radius=ft.BorderRadius(
                top_left=20, top_right=20,
                bottom_left=20 if es_mio else 5,
                bottom_right=5 if es_mio else 20
            ),
        )

        avatar = ft.CircleAvatar(foreground_image_src=avatar_src, radius=15)

        controles = [burbuja_texto, avatar] if es_mio else [avatar, burbuja_texto]
        return ft.Row(controls=controles, alignment=alineacion, vertical_alignment=ft.CrossAxisAlignment.END)

    @staticmethod
    def barra_input_chat(on_submit=None):
        return ft.Container(
            padding=ft.Padding(10, 10, 10, 10),
            bgcolor=Colores.FONDO,
            content=ft.Row(
                spacing=10,
                controls=[
                    ft.IconButton(icon=ft.Icons.EMOJI_EMOTIONS_OUTLINED, icon_color=Colores.GRIS_MEDIO),
                    ft.TextField(
                        expand=True,
                        hint_text="Escribe un mensaje",
                        bgcolor=Colores.INPUT_BG,
                        border_width=0,
                        border_radius=20,
                        content_padding=ft.Padding(15, 0, 15, 0),
                        text_size=14,
                        on_submit=on_submit # Permite pasar una función cuando le den a "Enter"
                    ),
                    ft.IconButton(icon=ft.Icons.ADD_CIRCLE_OUTLINE, icon_color=Colores.GRIS_MEDIO),
                    ft.IconButton(icon=ft.Icons.MIC_NONE, icon_color=Colores.GRIS_MEDIO),
                ]
            )
        )

    @staticmethod
    def item_mensaje(nombre, mensaje, hora, avatar_url, on_click, no_leidos=0, respondido=False):
        badge = ft.Container()
        if no_leidos > 0:
            badge = ft.Container(
                bgcolor=Colores.PRIMARIO,
                width=22, height=22, border_radius=11,
                alignment=ft.Alignment(0, 0),
                content=ft.Text(str(no_leidos), color="white", size=12, weight=ft.FontWeight.BOLD)
            )

        check_icon = ft.Container()
        if respondido:
            check_icon = ft.Icon(ft.Icons.DONE_ALL, size=16, color=Colores.PRIMARIO)

        return ft.Container(
            padding=ft.Padding(20, 15, 20, 15),
            ink=True,
            on_click=on_click, # Acción delegada a la vista principal
            content=ft.Row(
                spacing=15,
                controls=[
                    ft.CircleAvatar(
                        foreground_image_src=avatar_url,
                        radius=25,
                    ),
                    ft.Column(
                        expand=True, spacing=3,
                        controls=[
                            ft.Text(nombre, weight=ft.FontWeight.BOLD, size=16, color=Colores.TEXTO_PRIMARIO),
                            ft.Row(
                                spacing=5,
                                controls=[
                                    check_icon,
                                    ft.Text(
                                        mensaje,
                                        size=14,
                                        color=Colores.PRIMARIO if no_leidos > 0 else Colores.TEXTO_SECUNDARIO,
                                        max_lines=1, overflow=ft.TextOverflow.ELLIPSIS
                                    )
                                ]
                            )
                        ]
                    ),
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=5,
                        controls=[
                            ft.Text(hora, size=12, color=Colores.TEXTO_SECUNDARIO),
                            badge
                        ]
                    )
                ]
            )
        )

    @staticmethod
    def boton_menu(texto: str, icono: str, accion):

        return ft.Container(
            padding=ft.Padding(15, 15, 15, 15),
            bgcolor="white",
            border_radius=12,
            ink=True,
            on_click=accion,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=15,
                        controls=[
                            ft.Icon(icono, color=Colores.TEXTO_PRIMARIO), # Ícono dinámico
                            ft.Text(texto, size=15, weight=ft.FontWeight.W_600, color=Colores.TEXTO_PRIMARIO)
                        ]
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=Colores.TEXTO_SECUNDARIO)
                ]
            )
        )

    @staticmethod
    def navegar(page: ft.Page, ruta: str):
        page.run_task(page.push_route, ruta)

    @staticmethod
    def barra_navegacion(page: ft.Page, index_actual: int):
        # Esta función controla a dónde te lleva cada botón
        def cambiar_pestana(e):
            index = e.control.selected_index
            if index == 0:
                Componentes.navegar(page, "/feed") # Cambia esto por la ruta de tu Home
            elif index == 1:
                Componentes.navegar(page, "/explorar")
            elif index == 2:
                Componentes.navegar(page, "/mensajes")
            elif index == 3:
                Componentes.navegar(page, "/perfil")

        return ft.NavigationBar(
            selected_index=index_actual,
            on_change=cambiar_pestana,
            bgcolor=Colores.FONDO,
            indicator_color=Colores.GRIS_CLARO,
            destinations=[
                ft.NavigationBarDestination(
                    icon=ft.Image(src="home-2.svg", width=24, height=24, color=Colores.PRIMARIO)
                ),
                ft.NavigationBarDestination(
                    icon=ft.Image(src="Group-2.svg", width=24, height=24, color=Colores.PRIMARIO)
                ),
                ft.NavigationBarDestination(
                    icon=ft.Image(src="Chat.svg", width=24, height=24, color=Colores.PRIMARIO)
                ),
                ft.NavigationBarDestination(
                    icon=ft.Image(src="Profile.svg", width=24, height=24, color=Colores.PRIMARIO)
                ),
            ]
        )

    @staticmethod
    def barra_sistema(color_items="black"):

        return ft.Container(
            padding=ft.Padding(left=25, top=14, right=25, bottom=14),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    # Hora
                    ft.Text(
                        "9:41",
                        color=color_items,
                        weight=ft.FontWeight.BOLD,
                        size=15
                    ),
                    # Iconos
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.SIGNAL_CELLULAR_ALT, color=color_items, size=18),
                            ft.Icon(ft.Icons.WIFI, color=color_items, size=18),
                            ft.Icon(ft.Icons.BATTERY_FULL, color=color_items, size=18)
                        ]
                    )
                ]
            )
        )

    @staticmethod
    def header_atras(on_click):
        return ft.Container(
            # Usamos ft.Padding (Mayúscula) para evitar warnings
            padding=ft.Padding(left=20, top=10, right=0, bottom=0),

            # CORRECCIÓN AQUÍ: Usamos coordenadas (-1, 0) en lugar de center_left, por la version de flet
            alignment=ft.Alignment(-1, 0),

            content=ft.IconButton(
                icon=ft.Icons.ARROW_BACK_IOS,
                icon_size=20,
                icon_color=Colores.PRIMARIO,
                on_click=on_click,
                tooltip="Regresar"
            )
        )

    @staticmethod
    def tarjeta_mascota(mascota, on_click_card):
        imagen_url = mascota.get('foto', "")
        if not imagen_url: imagen_url = "placeholder.png"

        def info_item(img_src, texto):
            icono = ft.Image(src=img_src, width=20, color=Colores.PRIMARIO) if img_src else ft.Text("#", size=18, color=Colores.PRIMARIO, weight="bold")
            return ft.Row(
                spacing=5,
                width=120,
                controls=[
                    icono,
                    ft.Text(str(texto), size=13, color=Colores.TEXTO_PRIMARIO)
                ]
            )

        return ft.Container(
            bgcolor=Colores.INPUT_BG,
            border_radius=15,
            border=ft.Border.all(1, Colores.GRIS_CLARO),
            padding=10,
            on_click=lambda _: on_click_card(mascota),
            content=ft.Row(
                vertical_alignment="start",
                spacing=15,
                controls=[
                    ft.Stack([
                        ft.Image(
                            src=imagen_url,
                            width=130,
                            height=130,
                            fit="cover",
                            border_radius=10
                        ),
                        ft.Container(
                            padding=8,
                            content=ft.Icon(ft.Icons.FAVORITE, color="white", size=24)
                        )
                    ]),
                    ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(mascota.get('nombre', 'Sin nombre'), size=22, weight="bold", color=Colores.TEXTO_PRIMARIO),
                            ft.Row(
                                spacing=5,
                                controls=[
                                    info_item(None, mascota.get('edad', 'N/A')),
                                    info_item("Raza.png", mascota.get('raza', 'Mestizo'))
                                ]
                            ),
                            ft.Row(
                                spacing=5,
                                controls=[
                                    info_item("genero.png", mascota.get('genero', 'N/A')),
                                    info_item("social.png", mascota.get('socializacion', 'N/A'))
                                ]
                            ),
                            ft.Row(
                                spacing=5,
                                controls=[
                                    info_item("talla1.png", mascota.get('tamano', 'N/A')),
                                    info_item("dependencia.png", mascota.get('independencia', 'N/A'))
                                ]
                            )
                        ]
                    )
                ]
            )
        )


    @staticmethod
    def item_info_detalle(icono, titulo, valor):
        control_icono = ft.Image(src=icono, width=24, color=Colores.TEXTO_PRIMARIO) if ".png" in str(icono) else ft.Icon(icono, size=24, color=Colores.TEXTO_PRIMARIO)
        return ft.Row(
            width=160,
            spacing=10,
            controls=[
                control_icono,
                ft.Column(
                    spacing=0,
                    controls=[
                        ft.Text(titulo, size=14, weight="bold", color=Colores.TEXTO_PRIMARIO),
                        ft.Text(str(valor), size=13, color=Colores.TEXTO_SECUNDARIO)
                    ]
                )
            ]
        )

    @staticmethod
    def barra_adopcion(on_adoptar):
        return ft.Container(
            bgcolor="white",
            padding=ft.Padding(20, 15, 20, 15),
            shadow=ft.BoxShadow(blur_radius=15, color="#1A000000", offset=ft.Offset(0, -5)),
            content=ft.Row(
                spacing=15,
                controls=[
                    ft.Container(
                        bgcolor=Colores.PRIMARIO, border_radius=10, padding=12,
                        content=ft.Icon(ft.Icons.IOS_SHARE, color="white", size=24)
                    ),
                    ft.Container(
                        bgcolor=Colores.PRIMARIO, border_radius=10, padding=12,
                        content=ft.Icon(ft.Icons.FAVORITE, color="white", size=24)
                    ),
                    ft.Container(
                        expand=True, bgcolor=Colores.PRIMARIO, border_radius=10, padding=12,
                        alignment=ft.Alignment(0,0),
                        on_click=lambda _: on_adoptar(),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=10,
                            controls=[
                                ft.Icon(ft.Icons.PETS, color="white", size=24),
                                ft.Text("Adoptar", size=18, weight="bold", color="white")
                            ]
                        )
                    )
                ]
            )
        )

    @staticmethod
    def item_categoria(nombre, imagen_src, es_activo, on_click):
        borde = ft.Border.all(2, Colores.PRIMARIO) if es_activo else ft.Border.all(1, Colores.GRIS_CLARO)
        color_texto = Colores.PRIMARIO if es_activo else Colores.TEXTO_SECUNDARIO
        fuente_texto = Fuentes.NEGRILLA if es_activo else Fuentes.REGULAR
        color_tinta = Colores.PRIMARIO if es_activo else Colores.GRIS_MEDIO

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        width=60, height=60,
                        bgcolor=Colores.FONDO,
                        border_radius=15,
                        border=borde,
                        alignment=ft.Alignment(0, 0),
                        content=ft.Image(
                            src=imagen_src,
                            width=30, height=30,
                            fit="contain",
                            color=color_tinta
                        ),
                        on_click=on_click
                    ),
                    ft.Text(nombre, size=12, font_family=fuente_texto, color=color_texto)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
            )
        )


    @staticmethod
    def boton_navegacion(icono_src, activo, on_click):
        color_icono = Colores.PRIMARIO if activo else Colores.GRIS_MEDIO

        return ft.Container(
            content=ft.Image(
                src=icono_src,
                width=24,
                height=24,
                color=color_icono
            ),
            padding=10,
            border_radius=ft.BorderRadius.all(50),
            on_click=on_click,
            ink=True,
        )

    @staticmethod
    def boton_menu_refugio(texto: str, svg_path: str, accion):
        """Botón de menú que usa tus SVGs personalizados"""
        return ft.Container(
            on_click=accion,
            padding=ft.padding.symmetric(vertical=12, horizontal=20),
            bgcolor="white",
            border_radius=25,
            content=ft.Row(
                spacing=15,
                controls=[
                    ft.Image(
                        src=svg_path,
                        width=22,
                        height=22,
                        color=Colores.PRIMARIO
                    ),
                    ft.Text(
                        texto,
                        expand=True,
                        size=15,
                        weight="w500",
                        color=Colores.TEXTO_PRIMARIO
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=Colores.GRIS_CLARO, size=20)
                ]
            )
        )

    @staticmethod
    def visor_mapa(lat="-33.4489", lon="-70.6693", zoom=15):
        """Muestra una imagen real del mapa basada en coordenadas"""
        map_url = f"https://static-maps.yandex.ru/1.x/?ll={lon},{lat}&z={zoom}&l=map&size=600,300&pt={lon},{lat},pm2rdm"

        return ft.Container(
            height=200,
            border_radius=20,
            bgcolor=Colores.INPUT_BG,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src=map_url,
                fit="cover"
            ),
            on_click=lambda _: print("Abrir en Google Maps real...")
        )