import flet as ft
from config.theme import Colores, Componentes

def vista_mis_documentos(page: ft.Page):

    texto_estado_ine = ft.Text("Toca para subir archivo...", color=Colores.TEXTO_SECUNDARIO, size=14)
    texto_estado_ingresos = ft.Text("Toca para subir archivo...", color=Colores.TEXTO_SECUNDARIO, size=14)

    input_curp_ui = Componentes.input_con_etiqueta("CURP", "Ingresa tus 18 caracteres")

    def simular_subida_ine(e):
        texto_estado_ine.value = "INE_Frontal_2024.pdf"
        texto_estado_ine.color = Colores.PRIMARIO
        page.update()

    def simular_subida_ingresos(e):
        texto_estado_ingresos.value = "Comprobante_Nomina.pdf"
        texto_estado_ingresos.color = Colores.PRIMARIO
        page.update()

    def boton_subir_archivo(titulo, texto_estado, accion_simulada):
        return ft.Column(
            spacing=5,
            controls=[
                ft.Text(titulo, size=14, weight="bold", color=Colores.TEXTO_PRIMARIO),
                ft.Container(
                    padding=15,
                    bgcolor=Colores.INPUT_BG,
                    border_radius=12,
                    ink=True,
                    on_click=accion_simulada,
                    content=ft.Row(
                        alignment="spaceBetween",
                        controls=[
                            ft.Container(expand=True, content=texto_estado),
                            ft.Icon(ft.Icons.UPLOAD_FILE, color=Colores.PRIMARIO)
                        ]
                    )
                )
            ]
        )

    def guardar_documentos(e):
        curp = input_curp_ui.controls[1].value
        print(f"Guardando CURP: {curp} y archivos simulados...")

        page.snack_bar = ft.SnackBar(ft.Text("Documentos guardados correctamente"), bgcolor="green")
        page.snack_bar.open = True
        Componentes.navegar(page, "/perfil")

    return ft.View(
        route="/mis_documentos",
        bgcolor=Colores.FONDO,
        padding=0,
        navigation_bar=Componentes.barra_navegacion(page, index_actual=3),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    horizontal_alignment="center",
                    controls=[
                        Componentes.header_logo_atras(on_back=lambda _: Componentes.navegar(page, "/perfil")),

                        ft.Container(
                            expand=True,
                            padding=ft.Padding(30, 0, 30, 20),
                            content=ft.Column(
                                scroll=ft.ScrollMode.AUTO,
                                spacing=25,
                                controls=[
                                    ft.Text("Mis documentos", size=28, weight="bold", color=Colores.TEXTO_PRIMARIO),

                                    input_curp_ui,

                                    # Pasamos las funciones que simulan la carga
                                    boton_subir_archivo("Identificación Oficial (INE)", texto_estado_ine, simular_subida_ine),
                                    boton_subir_archivo("Comprobante de Ingresos", texto_estado_ingresos, simular_subida_ingresos),

                                    ft.Container(height=10),
                                    Componentes.boton_principal("Guardar documentos", guardar_documentos)
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )