import flet as ft
from config.theme import Colores, Componentes, Estilos
from utils.generador_pdf import Documentos
from services.adopciones_service import AdopcionesService

def vista_cuestionario(page: ft.Page):
    mascota = getattr(page, "mascota_actual", None)

    if not mascota:
        Componentes.navegar(page, "/feed")
        return ft.View(route="/cuestionario")

    estado = {"paso": 1}

    def crear_dd(label: str, opciones: list):
        return ft.Dropdown(
            label=label, options=[ft.dropdown.Option(opt) for opt in opciones],
            bgcolor=Colores.INPUT_BG, border_radius=10, border_width=0,
            label_style=Estilos.texto_negrita(size=13, color=Colores.TEXTO_SECUNDARIO),
            text_style=Estilos.texto_regular(size=14, color=Colores.TEXTO_PRIMARIO)
        )

    def crear_input(label: str, multiline=False, es_numero=False):
        return ft.TextField(
            label=label, multiline=multiline, min_lines=3 if multiline else 1,
            keyboard_type=ft.KeyboardType.NUMBER if es_numero else ft.KeyboardType.TEXT,
            bgcolor=Colores.INPUT_BG, border_radius=10, border_width=0,
            label_style=Estilos.texto_negrita(size=13, color=Colores.TEXTO_SECUNDARIO),
            text_style=Estilos.texto_regular(size=14, color=Colores.TEXTO_PRIMARIO)
        )

    dd_vivienda = crear_dd("¿Qué tipo de vivienda tienes?", ["Casa", "Departamento"])
    dd_bardeada = crear_dd("¿Está bardeada o protegida?", ["Sí", "No"])
    dd_propia = crear_dd("¿Tu casa es propia?", ["Sí, es propia", "No, es rentada"])
    dd_acuerdo = crear_dd("¿Todos están de acuerdo con la mascota?", ["Sí, todos de acuerdo", "No, hay dudas"])
    dd_ejercicio = crear_dd("¿Cuánto ejercicio diario le darás?", ["30 minutos", "1 hora", "Más de 1 hora"])

    dd_horas_solo = crear_dd("¿Cuántas horas al día se quedará solo?", ["Menos de 4 horas", "Entre 4 y 8 horas", "Más de 8 horas"])
    dd_lugar_solo = crear_dd("Si se queda solo, ¿dónde estará?", ["Dentro de la casa", "En el patio / jardín", "En una jaula / transportadora"])
    dd_lugar_dia = crear_dd("¿Dónde pasará la mayor parte del día?", ["Interior con la familia", "Exterior / Patio", "Ambos (libre acceso)"])
    dd_lugar_dormir = crear_dd("¿En dónde dormirá?", ["En mi cama / cuarto", "En su propia cama (interior)", "Afuera / Casa de perro"])
    dd_cepillado = crear_dd("¿Cuánto cepillado recibirá a la semana?", ["Diario", "1-2 veces por semana", "Ocasionalmente"])

    txt_presupuesto = crear_input("Presupuesto mensual destinado (Ej: 500)", es_numero=True)
    txt_razon = crear_input("¿Por qué quieres adoptar?", multiline=True)
    dd_espacio = crear_dd("¿Tienes espacio suficiente?", ["Sí, patio/jardín", "Sí, departamento con espacio", "No estoy seguro"])
    txt_convivencia = crear_input("¿Con quién convivirá? (miembros familia)", multiline=True)
    dd_ha_tenido = crear_dd("¿Has tenido mascotas antes?", ["Sí", "No"])

    txt_otras = crear_input("¿Tienes otras mascotas? Descríbelas", multiline=True)
    dd_adaptacion = crear_dd("¿Dispuesto a periodo de adaptación?", ["Sí, totalmente", "No, quiero que se adapte ya"])
    txt_motivacion = crear_input("Si ya tienes, ¿qué te motiva a tener más?", multiline=True)
    dd_mudanza = crear_dd("Si cambias de domicilio, ¿qué pasará?", ["Me lo llevo", "Lo regalo / adopción", "No sé"])
    txt_responsable = crear_input("¿Quién será el responsable principal?")

    pasos_ui = [
        ft.Column(visible=True, controls=[dd_vivienda, dd_bardeada, dd_propia, dd_acuerdo, dd_ejercicio]),
        ft.Column(visible=False, controls=[dd_horas_solo, dd_lugar_solo, dd_lugar_dia, dd_lugar_dormir, dd_cepillado]),
        ft.Column(visible=False, controls=[txt_presupuesto, txt_razon, dd_espacio, txt_convivencia, dd_ha_tenido]),
        ft.Column(visible=False, controls=[txt_otras, dd_adaptacion, txt_motivacion, dd_mudanza, txt_responsable])
    ]

    lbl_pasos = ft.Text("Paso 1 de 4", style=Estilos.subtitulo_bold(size=14, color=Colores.TEXTO_SECUNDARIO))

    def actualizar_ui():
        for i, col in enumerate(pasos_ui):
            col.visible = (i + 1 == estado["paso"])

        lbl_pasos.value = f"Paso {estado['paso']} de {len(pasos_ui)}"
        btn_siguiente.content.value = "Finalizar Adopción" if estado["paso"] == 4 else "Siguiente"
        page.update()

    def avanzar(e):
        if estado["paso"] < 4:
            estado["paso"] += 1
            actualizar_ui()
        else:
            user_info = getattr(page, "session_user_id", {})
            user_id = user_info.get("user_id", 1) if isinstance(user_info, dict) else 1

            motivo_resumen = f"Razon: {txt_razon.value} | Espacio: {dd_espacio.value} | Presupuesto: ${txt_presupuesto.value}"

            datos_mysql = {
                "user_id": user_id,
                "mascota_id": mascota.get('mascota_id', 1),
                "mensaje_motivo": motivo_resumen,
                "estatus": "Pendiente"
            }

            exito = AdopcionesService.crear_solicitud(datos_mysql)

            if exito:
                nombre_pet = mascota.get('nombre', 'Mascota')
                nombre_real = getattr(page, "session_user_name", "Adoptante Anónimo")

                try:
                    Documentos.generar_pdf_adopcion(nombre_pet, nombre_real, "Registrado en sistema")
                except Exception as e_pdf:
                    print(f"Aviso PDF: {e_pdf}")

                Componentes.navegar(page, "/solicitud_exitosa")
            else:
                page.snack_bar = ft.SnackBar(ft.Text("Error al enviar la solicitud. Intenta de nuevo."), bgcolor="red")
                page.snack_bar.open = True
                page.update()

    def retroceder(e=None):
        if estado["paso"] > 1:
            estado["paso"] -= 1
            actualizar_ui()
        else:
            Componentes.navegar(page, "/proceso_adopcion")

    btn_atras = ft.Container(content=ft.Text("Atrás", style=Estilos.subtitulo_bold(size=16, color=Colores.TEXTO_SECUNDARIO)), padding=10, ink=True, border_radius=10, on_click=retroceder)
    btn_siguiente = ft.Container(content=ft.Text("Siguiente", style=Estilos.subtitulo_bold(size=16, color="white")), bgcolor=Colores.PRIMARIO, padding=ft.Padding(20, 12, 20, 12), border_radius=10, ink=True, on_click=avanzar)

    return ft.View(
        route="/cuestionario", bgcolor=Colores.FONDO, padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True, spacing=0,
                    controls=[
                        Componentes.header_logo_atras(on_back=retroceder),
                        ft.Container(
                            expand=True, padding=20,
                            content=ft.Column(
                                expand=True, scroll=ft.ScrollMode.AUTO, spacing=20,
                                controls=[
                                    ft.Text(f"Adoptando a {mascota.get('nombre', '')} 🐾", style=Estilos.titulo_choncho(size=22)),
                                    lbl_pasos,
                                    *pasos_ui,
                                    ft.Container(height=20)
                                ]
                            )
                        ),
                        ft.Container(
                            padding=ft.Padding(20, 15, 20, 15), bgcolor=Colores.FONDO,
                            shadow=ft.BoxShadow(blur_radius=15, color=Colores.SOMBRA_TARJETA, offset=ft.Offset(0, -5)),
                            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[btn_atras, btn_siguiente])
                        )
                    ]
                )
            )
        ]
    )