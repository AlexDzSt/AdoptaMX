# AdoptaMX — Aplicación Móvil de Adopción de Mascotas

<p align="center">
  <img src="assets/perro-gato.png" alt="AdoptaMX Logo" width="200"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />
  <img src="https://img.shields.io/badge/Flet-Framework-purple" />
  <img src="https://img.shields.io/badge/MySQL-Database-orange?logo=mysql" />
</p>

---

## Descripción del Proyecto

**AdoptaMX** es una aplicación móvil multiplataforma (Android / iOS / Web) desarrollada con **Python + Flet**, que conecta a personas interesadas en adoptar mascotas con refugios de animales registrados en la plataforma.

El sistema contempla **dos tipos de usuario**: el adoptante y el empleado del refugio, cada uno con su propio flujo de pantallas y funcionalidades.

---

##  Funcionalidades del Sprint

###  Módulo de Usuario (Adoptante)

| Funcionalidad | Descripción |
|---|---|
| **Onboarding** | Pantallas de bienvenida animadas (5 slides con imagen y texto) |
| **Registro** | Creación de cuenta con validación y contraseña cifrada (SHA-256) |
| **Inicio de sesión** | Autenticación por correo y contraseña |
| **Feed de mascotas** | Listado de mascotas con filtros por especie (Perros, Gatos, Otros) y búsqueda por nombre/raza |
| **Detalle de mascota** | Tarjeta completa con fotos, características y descripción |
| **Proceso de adopción** | Flujo guiado de 2 etapas: explicación del proceso + aceptación de términos |
| **Cuestionario de adopción** | Formulario de 4 pasos con más de 15 preguntas sobre el hogar y estilo de vida |
| **Generación de PDF** | Documento de solicitud generado automáticamente al enviar el formulario |
| **Explorar refugios** | Búsqueda de refugios cercanos con integración a OpenStreetMap (API Overpass) y vista de mapa |
| **Chat** | Pantalla de mensajes y conversación con el refugio |
| **Perfil** | Visualización y edición de datos personales, dirección y documentos |
| **Notificaciones** | Pantalla de notificaciones del sistema |
| **Ajustes** | Configuración de cuenta y cierre de sesión |

###  Módulo de Refugio (Empleado)

| Funcionalidad | Descripción |
|---|---|
| **Login de refugio** | Inicio de sesión exclusivo para el personal del refugio |
| **Registro de empleado** | Alta de nuevos empleados del refugio |
| **Home del refugio** | Panel de control con inventario de mascotas y solicitudes |
| **Agregar mascota** | Formulario para registrar una nueva mascota con foto y todos sus atributos |
| **Editar mascota** | Lista de inventario y formulario de actualización de datos |
| **Perfil del refugio** | Información pública del refugio |
| **Gestión de solicitudes** | Vista de solicitudes de adopción con datos del solicitante, generación del PDF de evaluación |

---

##  Estructura del Proyecto

```
APP/
├── main.py                         # Punto de entrada de la aplicación
├── routes.py                       # Router central con todas las rutas
├── db.py                           # Configuración de conexión a MySQL
│
├── config/
│   └── theme.py                    # Sistema de diseño: colores, estilos y componentes reutilizables
│
├── services/
│   ├── mascotas_service.py         # CRUD de mascotas en la BD
│   ├── adopciones_service.py       # Creación de solicitudes de adopción
│   ├── solicitudes_service.py      # Consulta de solicitudes para el refugio
│   └── api_refugios.py             # Integración con OpenStreetMap (Overpass API)
│
├── utils/
│   └── generador_pdf.py            # Generación de PDF de solicitud de adopción
│
├── views/
│   ├── inicio/                     # Splash screen y pantallas de onboarding (5)
│   ├── login/                      # Registro, inicio de sesión (usuario y refugio)
│   ├── feed/                       # Feed principal, tarjeta de mascota, sub-feeds
│   ├── adopciones/                 # Proceso, cuestionario y confirmación de adopción
│   ├── refugios/                   # Explorar refugios cercanos
│   ├── chat/                       # Lista de mensajes y vista de conversación
│   ├── perfil/                     # Perfil, edición, dirección, documentos, ajustes
│   ├── notificaciones/             # Pantalla de notificaciones
│   └── refugio/                    # Panel del refugio: home, agregar, editar, perfil
│
├── assets/                         # Imágenes, íconos y SVGs
└── documentos/                     # PDFs de solicitud generados en tiempo de ejecución
```

---

##  Tecnologías Utilizadas

| Tecnología | Uso |
|---|---|
| **Python 3.12** | Lenguaje principal |
| **Flet** | Framework para UI multiplataforma (Flutter en Python) |
| **MySQL** | Base de datos relacional |
| **mysql-connector-python** | Driver para conexión a MySQL |
| **fpdf2** | Generación de documentos PDF |
| **requests** | Consumo de API REST (OpenStreetMap) |
| **hashlib** | Cifrado de contraseñas (SHA-256) |


---

##  Instalación y Configuración

### Prerrequisitos

- Python 3.12+
- MySQL 8.0+ (o XAMPP con MySQL)
- Git

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/adoptamx.git
cd adoptamx
```

### 2. Instalar dependencias

```bash
pip install flet mysql-connector-python fpdf2 requests
```

### 3. Configurar la base de datos

Importa el esquema SQL en tu MySQL:

```bash
mysql -u root -p < schema.sql
```

O copia las sentencias `CREATE TABLE` de la sección anterior y ejecútalas en MySQL Workbench / phpMyAdmin.

### 4. Configurar la conexión

Edita el archivo `db.py` con tus credenciales de MySQL:

```python
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="TU_CONTRASEÑA",   # ← Cambia esto
    database="adoptamx",
    port=3306
)
```

### 5. Ejecutar la aplicación

```bash
python main.py
```

---

##  Navegación y Rutas

La aplicación usa un sistema de rutas centralizado en `routes.py`. El flujo principal es:

```
/ (Splash)
  └─ /inicio1 → /inicio2 → /inicio3 → /inicio4 → /inicio5  (Onboarding)
       └─ /opciones
            ├─ /login_email → /feed
            │    ├─ /detalle_mascota → /proceso → /cuestionario → /solicitud_exitosa
            │    ├─ /explorar
            │    ├─ /mensajes → /conversacion
            │    ├─ /perfil → /perfil_usuario / /editar_direccion / /subir_documentos
            │    ├─ /notificaciones
            │    └─ /ajustes
            └─ /login_refugio → /home_refugio
                 ├─ /agregar_mascota
                 ├─ /editar_mascota → /form_editar
                 └─ /perfil_refugio
```

---

##  Generación de PDF

Al completar el cuestionario de adopción, el sistema genera automáticamente un PDF con los datos del solicitante y la mascota, almacenado en la carpeta `documentos/`:

```
documentos/
├── solicitud_Chato.pdf
├── solicitud_Lucas.pdf
└── solicitud_Siri.pdf
```

---

##  API Externa: OpenStreetMap

El módulo de **Explorar Refugios** consulta la API gratuita de **Overpass (OpenStreetMap)** para localizar refugios de animales en un radio de 30 km alrededor del usuario (coordenadas por defecto: Ciudad de México).

- **Endpoint:** `http://overpass-api.de/api/interpreter`
- **Fórmula de distancia:** Haversine (km entre dos coordenadas)
- **Resultado:** Lista ordenada de refugios del más cercano al más lejano
