import flet as ft
import asyncio
from config.theme import Componentes # Importamos tu navegador seguro

def vista_exito(page: ft.Page):

    # --- CONTENIDO CENTRAL ---
    contenido = ft.Column(
        alignment="center",
        horizontal_alignment="center",
        spacing=20,
        controls=[
            ft.Container(
                width=120,
                height=120,
                bgcolor="#1a2ecc71",
                border_radius=60,
                alignment=ft.Alignment(0, 0),
                content=ft.Icon(ft.Icons.CHECK_CIRCLE, size=100, color="#2ecc71"),
            ),
            ft.Text("¡Inicio de sesión\nexitoso!", size=28, weight="w900", color="#1a1a1a", text_align="center"),
            ft.Text("Redirigiendo...", size=14, color="#999999")
        ]
    )

    # --- BARRA SUPERIOR (Marca) ---
    header = ft.Container(
        padding=ft.Padding(0, 50, 0, 0),
        content=ft.Row(
            alignment="center",
            controls=[
                ft.Text(spans=[ft.TextSpan("Adopta", ft.TextStyle(size=24, weight="w900", color="#081f37")), ft.TextSpan("MX", ft.TextStyle(size=24, weight="w900", color="#ffb700"))])
            ]
        )
    )

    async def redirigir_automaticamente():
        await asyncio.sleep(2)

        # 2. Usamos tu función DRY para cambiar de pantalla sin errores rojos
        Componentes.navegar(page, "/feed")

    page.run_task(redirigir_automaticamente)

    # --- VISTA PRINCIPAL ---
    return ft.View(
        route="/exito",
        bgcolor="white",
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