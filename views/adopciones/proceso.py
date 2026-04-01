import flet as ft
from config.theme import Colores, Componentes, Estilos

def vista_proceso_adopcion(page: ft.Page):
    mascota = getattr(page, "mascota_actual", None)

    if not mascota:
        Componentes.navegar(page, "/feed")
        return ft.View(route="/proceso_adopcion")

    estado = {"paso": 1}

    def crear_paso_lista(numero: int, texto_bold: str, texto_normal: str):
        return ft.Row(
            vertical_alignment =ft.CrossAxisAlignment.START,
            controls=[
                ft.Container(
                    content=ft.Text(str(numero), style=Estilos.texto_negrita(size=14, color="white")),
                    bgcolor=Colores.SECUNDARIO, width=28, height=28,
                    alignment=ft.Alignment(0,0), border_radius=14
                ),
                ft.Column(
                    expand=True, spacing=2,
                    controls=[
                        ft.Text(texto_bold, style=Estilos.subtitulo_bold(size=14)),
                        ft.Text(texto_normal, style=Estilos.texto_regular(size=14, color=Colores.TEXTO_SECUNDARIO))
                    ]
                )
            ]
        )

    col_explicacion = ft.Column(
        visible=True, spacing=20,
        controls=[
            ft.Text("Proceso de Adopción", style=Estilos.titulo_choncho(size=24)),
            ft.Text("Estás a un paso de darle un hogar a una mascota necesitada. Por favor, lee cuidadosamente el proceso:", style=Estilos.texto_regular(size=14, color=Colores.TEXTO_SECUNDARIO)),
            crear_paso_lista(1, "Completa el cuestionario.", "Necesitamos conocerte bien y asegurarnos que tu mascota tenga un buen hogar."),
            crear_paso_lista(2, "Sube tus documentos.", "Identificación oficial y comprobante de domicilio para verificar tu identidad."),
            crear_paso_lista(3, "Agendar una visita.", "Virtual o presencial para asegurarnos de que tu hogar es seguro para la mascota."),
            crear_paso_lista(4, "Notificación del refugio.", "Te contactarán por mensaje para notificar si la adopción fue aceptada.")
        ]
    )

    chk_terminos = ft.Checkbox(
        label="Estoy de acuerdo con los términos y condiciones.",
        value=False,
        label_style=Estilos.texto_regular(size=14, color=Colores.TEXTO_PRIMARIO),
        on_change=lambda e: habilitar_boton()
    )

    col_terminos = ft.Column(
        visible=False, spacing=20,
        controls=[
            ft.Text("Términos y Condiciones", style=Estilos.titulo_choncho(size=24)),
            ft.Text("Antes de continuar, recuerda que adoptar es una responsabilidad que durará toda la vida de la mascota. Al continuar, aceptas que el refugio realizará entrevistas, visitas a tu domicilio y puede pedirte comprobantes. También, aceptas que toda la información proporcionada es verídica.", style=Estilos.texto_regular(size=14, color=Colores.TEXTO_SECUNDARIO)),
            ft.Container(height=10),
            chk_terminos
        ]
    )


    def habilitar_boton():
        btn_continuar.disabled = not chk_terminos.value
        page.update()

    def avanzar(e):
        if estado["paso"] == 1:
            estado["paso"] = 2
            col_explicacion.visible = False
            col_terminos.visible = True
            habilitar_boton() # Checamos si ya estaba marcado
        else:
            Componentes.navegar(page, "/cuestionario")

    def retroceder(e=None):
        if estado["paso"] == 2:
            estado["paso"] = 1
            col_terminos.visible = False
            col_explicacion.visible = True
            btn_continuar.disabled = False
            page.update()
        else:
            Componentes.navegar(page, "/detalle_mascota")

    # Botonera
    btn_atras = ft.TextButton("Atrás", on_click=retroceder)
    btn_continuar = ft.ElevatedButton(
        content=ft.Text("Continuar", style=Estilos.subtitulo_bold(size=16, color="white")),
        bgcolor=Colores.PRIMARIO, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        on_click=avanzar
    )

    return ft.View(
        route="/proceso_adopcion", bgcolor=Colores.FONDO, padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True, spacing=0,
                    controls=[
                        Componentes.header_logo_atras(on_back=retroceder),
                        ft.Container(
                            expand=True, padding=25,
                            content=ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, controls=[col_explicacion, col_terminos])
                        ),
                        ft.Container(
                            padding=ft.Padding(20, 15, 20, 15), bgcolor=Colores.FONDO,
                            shadow=ft.BoxShadow(blur_radius=15, color=Colores.SOMBRA_TARJETA, offset=ft.Offset(0, -5)),
                            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[btn_atras, btn_continuar])
                        )
                    ]
                )
            )
        ]
    )