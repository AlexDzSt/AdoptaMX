import flet as ft
from config.theme import Colores, Estilos, Componentes
from services.mascotas_service import MascotasService

def vista_feed(page: ft.Page, categoria_inicial="Todos"):
    estado = {"categoria_actual": categoria_inicial, "busqueda_actual": ""}

    assets_categorias = {
        "Todos": "todos copy.png",
        "Perro": "perro.png",
        "Gato":  "gato.png",
        "Otros": "otros.png",
    }

    fila_categorias = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=15)
    lista_mascotas = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=15)

    def renderizar_categorias():
        fila_categorias.controls.clear()
        for nombre_cat, ruta_img in assets_categorias.items():
            es_activo = (nombre_cat == estado["categoria_actual"])
            widget = Componentes.item_categoria(
                nombre=nombre_cat,
                imagen_src=ruta_img,
                es_activo=es_activo,
                on_click=lambda _, cat=nombre_cat: cambiar_categoria(cat)
            )
            fila_categorias.controls.append(widget)
        try: fila_categorias.update()
        except: pass

    def cambiar_categoria(nueva_categoria):
        estado["categoria_actual"] = nueva_categoria
        renderizar_categorias()
        cargar_mascotas()

    def cargar_mascotas(busqueda=None):
        if busqueda is not None:
            estado["busqueda_actual"] = busqueda

        filtros = {}

        if estado["categoria_actual"] != "Todos":
            if estado["categoria_actual"] == "Otros":
                filtros["especie"] = "Otro"  # ¡Adiós a la 's'!
            else:
                filtros["especie"] = estado["categoria_actual"]

        if estado["busqueda_actual"]:
            filtros["q"] = estado["busqueda_actual"]

        try:
            datos = MascotasService.obtener_mascotas(filtros)
        except Exception as e:
            print(f"🛑 Error en el Feed: {e}")
            datos = []

        lista_mascotas.controls.clear()

        if not datos:
            lista_mascotas.controls.append(
                ft.Container(
                    padding=40, alignment=ft.Alignment(0, 0),
                    content=ft.Text("No se encontraron mascotas", color=Colores.TEXTO_SECUNDARIO)
                )
            )
        else:
            def ver_detalle(mascota_tocada):
                page.mascota_actual = mascota_tocada
                Componentes.navegar(page, "/detalle_mascota")

            for mascota in datos:
                card = Componentes.tarjeta_mascota(
                    mascota=mascota,
                    on_click_card=ver_detalle
                )
                lista_mascotas.controls.append(card)

        try: lista_mascotas.update()
        except: pass

    # Header con buscador
    header = ft.Container(
        padding=ft.Padding(20, 10, 20, 10),
        content=ft.Column([
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    Estilos.crear_logo(),
                    ft.Container(
                        content=ft.Image(src="notification.svg", width=24, height=24, color=Colores.PRIMARIO),
                        on_click=lambda _: page.go("/notificaciones")
                    )
                ]
            ),
            ft.TextField(
                hint_text="Buscar mascota...",
                prefix_icon=ft.Icons.SEARCH,
                bgcolor=Colores.INPUT_BG,
                border_radius=10,
                border_width=0,
                text_style=Estilos.texto_regular(),
                on_submit=lambda e: cargar_mascotas(busqueda=e.control.value),
                on_change=lambda e: cargar_mascotas(busqueda=e.control.value) if e.control.value == "" else None
            )
        ])
    )

    # Carga inicial
    renderizar_categorias()
    cargar_mascotas()

    return ft.View(
        route="/feed",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=0),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        header,
                        ft.Container(padding=ft.Padding(20, 0, 20, 0), content=fila_categorias),
                        ft.Container(
                            padding=ft.Padding(20, 10, 20, 0),
                            content=ft.Text("Explorar", style=Estilos.subtitulo_bold(size=20))
                        ),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(20, 10, 20, 10),
                            content=lista_mascotas
                        )
                    ]
                )
            )
        ]
    )