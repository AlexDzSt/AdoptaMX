import flet as ft
import asyncio
from config.theme import aplicar_configuracion_global
from routes import Router

async def main(page: ft.Page):
    aplicar_configuracion_global(page)

    router = Router(page)
    page.on_route_change = router.route_change
    page.on_view_pop = router.view_pop

    page.theme = ft.Theme(
        page_transitions=ft.PageTransitionsTheme(
            ios=ft.PageTransitionTheme.CUPERTINO,
            android=ft.PageTransitionTheme.FADE_UPWARDS
        )
    )

    page.update()

    await page.push_route("/")
    await asyncio.sleep(3)
    await page.push_route("/inicio1")

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")