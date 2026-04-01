import flet as ft
from config.theme import Colores, Componentes

def vista_conversacion(page: ft.Page):

    avatar_mio = "assets/Pablo.png"
    avatar_otro = "assets/Jhonny.jpg"

    # --- 1. HISTORIAL DE MENSAJES ---
    chat_historial = ft.ListView(
        expand=True,
        spacing=15,
        padding=ft.Padding(20, 20, 20, 20),
        auto_scroll=True,
        controls=[
            ft.Container(content=ft.Text("1:50 pm", size=12, color=Colores.GRIS_MEDIO), alignment=ft.Alignment(0,0), margin=ft.Margin(0, 0, 0, 10)),
            Componentes.burbuja_chat("Buen día. Me comunico\npara agendar una cita.", True, avatar_mio),
            Componentes.burbuja_chat("Hola. Buen día. Tengo\ndisponible el 13 de\nnoviembre a las 12pm", False, avatar_otro),
            Componentes.burbuja_chat("¿Esta bien ese dia?", False, avatar_otro),
            Componentes.burbuja_chat("¡Me queda perfecto!", True, avatar_mio),
            Componentes.burbuja_chat("¡Muchas gracias!", True, avatar_mio),
            Componentes.burbuja_chat("no tendra un perro marca apple?", False, avatar_otro),
            Componentes.burbuja_chat("¡Hasta luego!", False, avatar_otro),
        ]
    )

    # 🌟 LA MAGIA DE ENVIAR MENSAJES 🌟
    def enviar_mensaje(e):
        # e.control es el TextField. Sacamos lo que escribiste.
        texto = e.control.value

        # Si no está vacío (para no mandar burbujas en blanco)
        if texto.strip() != "":
            # 1. Creamos la nueva burbuja de diseño
            nueva_burbuja = Componentes.burbuja_chat(texto, es_mio=True, avatar_src=avatar_mio)

            # 2. La pegamos en la lista de mensajes
            chat_historial.controls.append(nueva_burbuja)

            # 3. Limpiamos la barra donde escribiste
            e.control.value = ""

            # 4. Actualizamos la pantalla para que se vea la animación
            page.update()

    # --- 2. RETORNO DE LA VISTA (Ensamblaje final) ---
    return ft.View(
        route="/conversacion",
        bgcolor=Colores.FONDO,
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=0,
                    controls=[
                        # 🌟 CORRECCIÓN: Botón de regresar seguro
                        Componentes.header_chat("Jhonny Beltran 69", avatar_otro, on_back=lambda _: Componentes.navegar(page, "/mensajes")),

                        chat_historial,

                        # 🌟 CORRECCIÓN: Conectamos la barra con la función de enviar
                        Componentes.barra_input_chat(on_submit=enviar_mensaje)
                    ]
                )
            )
        ]
    )