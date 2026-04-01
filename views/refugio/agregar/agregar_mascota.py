import flet as ft
from config.theme import Colores, Componentes, Estilos
from services.mascotas_service import MascotasService

def vista_agregar_mascota(page: ft.Page):
    if not hasattr(page, "session_staff_id"):
        Componentes.navegar(page, "/login_refugio")
        return ft.View(route="/agregar_mascota")

    def in_text(hint, multi=False):
        return ft.TextField(
            hint_text=hint,
            bgcolor=Colores.INPUT_BG,
            border_radius=12,
            border=ft.InputBorder.NONE,
            content_padding=20,
            multiline=multi,
            min_lines=3 if multi else 1,
            text_style=Estilos.texto_regular()
        )

    img_preview = ft.Image(src = "", width=140, height=140, border_radius=70, visible=False)

    in_url = ft.TextField(
        hint_text="URL de la imagen",
        bgcolor=Colores.INPUT_BG,
        border_radius=12,
        border=ft.InputBorder.NONE,
        content_padding=20
    )

    def cargar_imagen(e):
        if in_url.value:
            img_preview.src = in_url.value
            img_preview.visible = True
            page.update()

    cont_foto = ft.Column(
        horizontal_alignment="center",
        controls=[
            img_preview,
            in_url,
            ft.Button("Cargar imagen", on_click=cargar_imagen)
        ]
    )

    drop_especie = ft.Dropdown(
        hint_text="Especie",
        bgcolor=Colores.INPUT_BG,
        border_radius=25,
        border=ft.InputBorder.NONE,
        options=[
            ft.dropdown.Option("Perro"),
            ft.dropdown.Option("Gato"),
            ft.dropdown.Option("Otro")
        ]
    )

    in_nombre = in_text("Nombre de la mascota")
    in_edad = in_text("Edad")
    in_raza = in_text("Raza")

    drop_talla = ft.Dropdown(
        hint_text="Talla",
        expand=True,
        bgcolor=Colores.INPUT_BG,
        border_radius=25,
        border=ft.InputBorder.NONE,
        options=[
            ft.dropdown.Option("Pequeño"),
            ft.dropdown.Option("Mediano"),
            ft.dropdown.Option("Grande")
        ]
    )

    drop_genero = ft.Dropdown(
        hint_text="Género",
        expand=True,
        bgcolor=Colores.INPUT_BG,
        border_radius=25,
        border=ft.InputBorder.NONE,
        options=[
            ft.dropdown.Option("Macho"),
            ft.dropdown.Option("Hembra")
        ]
    )

    in_social = in_text("Socialización")
    in_indepen = in_text("Independencia")
    in_historia = in_text("Historia", multi=True)
    in_opinion = in_text("Opinión", multi=True)

    def guardar_mascota(e):
        if not drop_especie.value or not in_nombre.value or not in_url.value:
            page.snack_bar = ft.SnackBar(ft.Text("⚠️ Especie, nombre y foto obligatorios"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        datos = {
            "refugio_id": getattr(page, "session_refugio_id", 1),
            "especie": drop_especie.value,
            "nombre": in_nombre.value,
            "edad": in_edad.value or "Desconocida",
            "raza": in_raza.value or "Mestizo",
            "tamano": drop_talla.value or "Mediano",
            "genero": drop_genero.value or "Desconocido",
            "socializacion": in_social.value or "No especificado",
            "independencia": in_indepen.value or "No especificado",
            "descripcion": in_historia.value or "Sin historia",
            "opinion_rescatista": in_opinion.value or "Sin opinión",
            "foto": in_url.value
        }

        try:
            if MascotasService.agregar_mascota(datos):
                page.snack_bar = ft.SnackBar(ft.Text("¡Mascota publicada!"), bgcolor="green")
                page.snack_bar.open = True
                Componentes.navegar(page, "/home_refugio")
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Error al guardar"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    return ft.View(
        route="/agregar_mascota",
        bgcolor=Colores.FONDO,
        navigation_bar=Componentes.barra_navegacion_refugio(page, index_actual=1),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.Container(
                            padding=25,
                            bgcolor="white",
                            content=Componentes.header_staff(page)
                        ),
                        ft.Container(
                            expand=True,
                            padding=20,
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=15,
                                horizontal_alignment="center",
                                controls=[
                                    ft.Text("Nueva Mascota", style=Estilos.titulo_choncho(size=24)),
                                    cont_foto,
                                    drop_especie,
                                    in_nombre,
                                    in_edad,
                                    in_raza,
                                    ft.Row([drop_talla, drop_genero]),
                                    in_social,
                                    in_indepen,
                                    in_historia,
                                    in_opinion,
                                    Componentes.boton_principal("Publicar Mascota", guardar_mascota),
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )