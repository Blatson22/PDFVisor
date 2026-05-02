# Visor PDF con Flask

Este proyecto es un visor de documentos PDF sencillo pero **escalable**.  
Utiliza **Flask** como backend, **SQLAlchemy** + SQLite para almacenar metadatos y **pdf.js** para renderizar los PDFs en el navegador.

## Características

* Subida de archivos PDF (máx. 20 MB).
* Listado de PDFs subidos con información de tamaño y fecha.
* Visualización de PDFs en una página usando pdf.js (sin plugins).
* Descarga de los PDFs.
* Arquitectura preparada para escalar:
  * Dockerfile listo para contenedorización.
  * En producción se sugiere usar **gunicorn** + **Nginx**.
  * La base de datos SQLite puede migrarse fácilmente a PostgreSQL/MySQL.

## Requisitos

* Python 3.11+ (se incluye en el Dockerfile).
* `pip` para instalar dependencias.

## Instalación y ejecución local

```bash
# 1. Clonar el repositorio (si aún no lo has hecho)
git clone <url-del-repositorio>
cd "Pdf app"

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la aplicación
python run.py
```

Abre tu navegador y visita `http://127.0.0.1:5000`.

## Ejecutar con Docker

```bash
docker build -t pdf-viewer .
docker run -p 5000:5000 pdf-viewer
```

La aplicación quedará disponible en `http://localhost:5000`.

## Estructura del proyecto

```
.
├── app
│   ├── __init__.py      # fábrica de la aplicación Flask
│   ├── models.py        # modelo SQLAlchemy (Document)
│   ├── routes.py        # rutas y lógica de negocio
│   └── templates/       # plantillas Jinja2
│       ├── base.html
│       ├── index.html
│       └── view.html
├── Dockerfile           # para contenedores
├── requirements.txt     # dependencias de Python
├── run.py               # punto de entrada para desarrollo
└── README.md            # este archivo
```

## Próximos pasos (escalabilidad)

* **Base de datos**: migrar a PostgreSQL y usar variables de entorno para la URL.
* **Autenticación**: añadir JWT o sesiones para usuarios.
* **Cache**: integrar Redis para PDFs muy solicitados.
* **Orquestación**: desplegar en Kubernetes con helm charts.

---

¡Listo! Ahora puedes subir y visualizar PDFs desde cualquier navegador y, cuando lo necesites, desplegar la aplicación en la red para que otros dispositivos la usen.
