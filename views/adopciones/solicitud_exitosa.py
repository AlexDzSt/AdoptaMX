import flet as ft
import asyncio
from config.theme import Colores, Estilos, Componentes

def vista_solicitud_exitosa(page: ft.Page):

    # --- CONTENIDO CENTRAL ---
    contenido = ft.Column(
        alignment="center",
        horizontal_alignment="center",
        spacing=20,
        controls=[
            ft.Container(
                width=120,
                height=120,
                bgcolor="#1a2ecc71", # Fondo verde transparente
                border_radius=60,
                alignment=ft.Alignment(0, 0),
                content=ft.Icon(ft.Icons.CHECK_CIRCLE, size=100, color="#2ecc71"),
            ),
            # 🌟 Usamos tu estilo choncho
            ft.Text("¡Solicitud de adopción\nexitosa!", style=Estilos.titulo_choncho(size=28), text_align="center"),
            # 🌟 Usamos tu texto regular
            ft.Text("Redirigiendo al inicio...", style=Estilos.texto_regular(size=14, color=Colores.TEXTO_SECUNDARIO))
        ]
    )

    # --- BARRA SUPERIOR (Marca) ---
    header = ft.Container(
        padding=ft.Padding(0, 50, 0, 0),
        content=ft.Row(
            alignment="center",
            controls=[
                Estilos.crear_logo()
            ]
        )
    )

    async def redirigir_automaticamente():
        await asyncio.sleep(2) # Espera 2 segundos
        Componentes.navegar(page, "/feed") # Lo manda al inicio

    page.run_task(redirigir_automaticamente)

    return ft.View(
        route="/solicitud_exitosa", # 🌟 ¡Ajustamos la ruta para que coincida con el cuestionario!
        bgcolor=Colores.FONDO,
        padding=20,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                expand=True,
                alignment="center",
                horizontal_alignment="center",
                controls=[
                    header,
                    ft.Container(height=50),
                    contenido
                ]
            )
        ]
    )