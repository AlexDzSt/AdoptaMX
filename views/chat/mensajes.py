import flet as ft
from config.theme import Colores, Estilos, Componentes

def vista_mensajes(page: ft.Page):

    header = ft.Container(
        padding=ft.Padding(20, 10, 20, 10),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                Estilos.crear_logo(),
                ft.Container(
                    content=ft.Image(src="Notification.svg", width=24, height=24, color=Colores.PRIMARIO),
                    on_click=lambda _: print("Abrir notificaciones")
                )
            ]
        )
    )

    titulo = ft.Container(
        padding=ft.Padding(20, 10, 20, 10),
        content=ft.Text("Mensajes", style=Estilos.titulo_choncho(size=32))
    )

    # 🌟 CORRECCIÓN: Usamos Componentes.navegar para evitar los textos rojos
    def abrir_chat(e):
        Componentes.navegar(page, "/conversacion")

    lista_mensajes = ft.ListView(
        expand=True,
        spacing=0,
        controls=[
            Componentes.item_mensaje("Jhonny Beltran 69", "no tiene un perro marca apple?", "10:25 pm", "Jhonny.jpg", abrir_chat, no_leidos=1, respondido=True),
            Componentes.item_mensaje("Arquitecto del gol", "Hola", "Mañana", "arqui.jpg", abrir_chat),
            Componentes.item_mensaje("Dominik Mysterio", "Hola", "23 Jul", "https://images.unsplash.com/photo-1599566150163-29194dcaad36?w=100&auto=format&fit=crop&q=60", abrir_chat),
            Componentes.item_mensaje("Pablo Medina", "Hola", "22 May", "Pablo.png", abrir_chat),
            Componentes.item_mensaje("John Cena", "My name is John Cena", "1 Mar", "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&auto=format&fit=crop&q=60", abrir_chat),
        ]
    )

    return ft.View(
        route="/mensajes",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=2),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True, spacing=0,
                    controls=[header, titulo, lista_mensajes]
                )
            )
        ]
    )