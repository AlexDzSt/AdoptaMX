import flet as ft
import asyncio

from views.inicio.pantalla_splash import vista_splash
from views.inicio.opciones import vista_opciones_ingreso
from views.login.Iniciar_sesion import vista_login_email
from views.login.Registrarse import vista_registro
from views.login.pantalla_exito import vista_exito
from views.login.Iniciar_sesion_refugio import vista_login_refugio
from views.login.registrar_empleado import vista_registro_empleado
from views.feed.feed import vista_feed
from views.feed.tarjeta_macota import vista_detalle_mascota
from views.refugios.explorar import vista_explorar
from views.chat.mensajes import vista_mensajes
from views.chat.chat import vista_conversacion
from views.perfil.pantalla_perfil import vista_perfil
from views.perfil.editar_perfil import vista_editar_perfil
from views.perfil.editar_direccion import vista_editar_direccion
from views.perfil.subir_documentos import vista_mis_documentos
from config.theme import Componentes
from views.notificaciones.notificaciones import vista_notificaciones
from views.refugio.feed.home_refugio import vista_home_refugio
from views.refugio.agregar.agregar_mascota import vista_agregar_mascota
from views.refugio.actualizar.editar_mascotas import vista_editar_mascota
from views.refugio.perfil.pantalla_perfil import vista_perfil_refugio
from views.refugio.actualizar.form_editar import vista_form_editar
from views.adopciones.cuestionario import vista_cuestionario
from views.adopciones.proceso import vista_proceso_adopcion
from views.adopciones.solicitud_exitosa import vista_solicitud_exitosa
from views.perfil.ajustes import vista_ajustes


class Router:
    def __init__(self, page: ft.Page):
        self.page = page

        # Diccionario maestro de rutas
        self.routes = {
            "/": vista_splash,

            "/inicio1": lambda p: Componentes.vista_onboarding(p, "/inicio1", "inicio1.png", "¡Bienvenido!", "/inicio2"),
            "/inicio2": lambda p: Componentes.vista_onboarding(p, "/inicio2", "inicio2.jpg", "Encuentra tu amigo", "/inicio3"),
            "/inicio3": lambda p: Componentes.vista_onboarding(p, "/inicio3", "inicio3.jpg", "Adopta con amor", "/inicio4"),
            "/inicio4": lambda p: Componentes.vista_onboarding(p, "/inicio4", "inicio4.jpg", "Cuídalos bien", "/inicio5"),
            "/inicio5": lambda p: Componentes.vista_onboarding(p, "/inicio5", "inicio5.jpg", "¡Comencemos!", "/opciones"),

            "/opciones": vista_opciones_ingreso,
            "/login_email": vista_login_email,
            "/login_refugio": vista_login_refugio,
            "/registro": vista_registro,
            "/exito": vista_exito,
            "/detalle_macota": vista_detalle_mascota,


            "/feed": lambda p: vista_feed(p, categoria_inicial="Todos"),
            "/perros": lambda p: vista_feed(p, categoria_inicial="Perro"),
            "/gatos": lambda p: vista_feed(p, categoria_inicial="Gato"),
            "/otros": lambda p: vista_feed(p, categoria_inicial="Otros"),
            "/detalle_mascota" : vista_detalle_mascota,



            "/explorar": vista_explorar,
            "/mensajes": vista_mensajes,
            "/conversacion": vista_conversacion,
            "/perfil": vista_perfil,
            "/perfil_usuario": vista_editar_perfil,
            "/editar_direccion": vista_editar_direccion,
            "/subir_documentos": vista_mis_documentos,
            "/notificaciones": vista_notificaciones,
            "/ajustes": vista_ajustes,

            "/home_refugio": vista_home_refugio,
            "/registro_empleado": vista_registro_empleado,
            "/agregar_mascota": vista_agregar_mascota,
            "/editar_mascota": vista_editar_mascota,
            "/perfil_refugio": vista_perfil_refugio,
            "/form_editar" : vista_form_editar,
            "/proceso" : vista_proceso_adopcion,
            "/cuestionario": vista_cuestionario,
            "/solicitud_exitosa": vista_solicitud_exitosa


        }

    def route_change(self, route):
        self.page.views.clear()

        vista_funcion = self.routes.get(self.page.route)

        if vista_funcion:
            try:
                nueva_vista = vista_funcion(self.page)
                self.page.views.append(nueva_vista)
                print(f"Navegando a: {self.page.route}")
            except Exception as e:
                print(f"Error cargando {self.page.route}: {e}")
        else:
            print(f"Ruta no encontrada: {self.page.route}")
            Componentes.navegar(self.page, "/inicio1")

        self.page.update()

    def view_pop(self, view):
        self.page.views.pop()
        top_view = self.page.views[-1]
        Componentes.navegar(self.page, top_view.route)