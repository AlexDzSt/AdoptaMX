import flet as ft
import asyncio
from config.theme import Colores, Estilos, Componentes
from services.api_refugios import ServicioRefugios

def vista_explorar(page: ft.Page):
    estado = {
        "refugios_cargados": [],
        "viendo_mapa": False
    }

    lista_refugios = ft.ListView(expand=True, padding=ft.Padding(20, 10, 20, 20), spacing=0, visible=True)

    mapa_container = ft.Container(
        expand=True, padding=20, visible=False,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                Componentes.visor_mapa(lat="19.4326", lon="-99.1332", zoom=12),
                ft.Container(height=10),
                ft.Text("📍 Refugios en tu zona", style=Estilos.subtitulo_bold(size=18)),
                ft.Text("Los refugios cercanos se muestran en el mapa.", style=Estilos.texto_regular(size=14, color=Colores.TEXTO_SECUNDARIO), text_align="center")
            ]
        )
    )

    def tarjeta_refugio(nombre, distancia, direccion, imagen):
        return ft.Container(
            bgcolor=Colores.FONDO, border_radius=15,
            padding=ft.Padding(15, 15, 15, 15),
            margin=ft.Margin(bottom=15, left=0, top=0, right=0),
            border=ft.Border.all(1, Colores.GRIS_CLARO),
            shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_TARJETA),
            content=ft.Row(
                spacing=15,
                controls=[
                    ft.Image(src=imagen, width=80, height=80, fit="cover", border_radius=10, error_content=ft.Icon(ft.Icons.HOUSE)),
                    ft.Column(
                        expand=True, spacing=3,
                        controls=[
                            ft.Text(nombre, weight=ft.FontWeight.BOLD, size=16, color=Colores.TEXTO_PRIMARIO),
                            ft.Row(spacing=5, controls=[ft.Icon(ft.Icons.PLACE, size=14, color=Colores.TEXTO_SECUNDARIO), ft.Text(f"A {distancia} km de ti", size=12, color=Colores.TEXTO_SECUNDARIO)]),
                            ft.Text(direccion, size=12, color=Colores.TEXTO_SECUNDARIO, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
                        ]
                    )
                ]
            )
        )

    def filtrar_refugios(e):
        termino = e.control.value.lower()
        lista_refugios.controls.clear()

        resultados_filtrados = [
            ref for ref in estado["refugios_cargados"]
            if termino in ref['nombre'].lower() or termino in ref['direccion'].lower()
        ]

        if not resultados_filtrados:
            lista_refugios.controls.append(
                ft.Container(
                    alignment=ft.Alignment(0,0), padding=40,
                    content=ft.Text("No coinciden refugios con tu búsqueda.", color=Colores.TEXTO_SECUNDARIO)
                )
            )
        else:
            for ref in resultados_filtrados:
                lista_refugios.controls.append(tarjeta_refugio(ref['nombre'], ref['distancia'], ref['direccion'], ref['imagen']))
        page.update()

    def alternar_vista(e):
        estado["viendo_mapa"] = not estado["viendo_mapa"]

        if estado["viendo_mapa"]:
            lista_refugios.visible = False
            mapa_container.visible = True
            btn_vista.content.controls[0].name = ft.Icons.LIST
            btn_vista.content.controls[1].value = "Ver Lista"
        else:
            lista_refugios.visible = True
            mapa_container.visible = False
            btn_vista.content.controls[0].name = ft.Icons.MAP
            btn_vista.content.controls[1].value = "Ver Mapa"

        page.update()

    btn_vista = ft.Container(
        padding=ft.Padding(12, 8, 12, 8),
        bgcolor=Colores.GRIS_CLARO, border_radius=20,
        ink=True, on_click=alternar_vista,
        content=ft.Row(
            spacing=5,
            controls=[
                ft.Icon(ft.Icons.MAP, color=Colores.PRIMARIO, size=16),
                ft.Text("Ver Mapa", size=13, weight=ft.FontWeight.BOLD, color=Colores.TEXTO_PRIMARIO)
            ]
        )
    )

    header = ft.Container(
        padding=ft.Padding(top=10, left=20, right=20, bottom=10),
        content=ft.Column(
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Explorar", style=Estilos.titulo_choncho(size=32)),
                        btn_vista
                    ]
                ),
                ft.TextField(
                    hint_text="Buscar refugio por nombre o zona...",
                    prefix_icon=ft.Icons.SEARCH,
                    bgcolor=Colores.INPUT_BG,
                    border_radius=12, border_width=0,
                    text_style=Estilos.texto_regular(),
                    on_change=filtrar_refugios
                ),
                ft.Text("Encuentra refugios y centros de adopción.", style=Estilos.subtitulo_bold(size=14, color=Colores.TEXTO_SECUNDARIO))
            ]
        )
    )

    async def iniciar_busqueda():
        lista_refugios.controls.append(ft.Container(alignment=ft.Alignment(0,0), padding=50, content=ft.ProgressRing(color=Colores.PRIMARIO)))
        page.update()

        await asyncio.sleep(1)
        lat, lon = 19.4326, -99.1332

        estado["refugios_cargados"] = ServicioRefugios.obtener_refugios_cercanos(lat, lon, radio_km=30)

        lista_refugios.controls.clear()
        for ref in estado["refugios_cargados"]:
            lista_refugios.controls.append(tarjeta_refugio(ref['nombre'], ref['distancia'], ref['direccion'], ref['imagen']))
        page.update()

    vista = ft.View(
        route="/explorar",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=1),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(expand=True, spacing=0, controls=[header, lista_refugios, mapa_container])
            )
        ]
    )

    page.run_task(iniciar_busqueda)
    return vista