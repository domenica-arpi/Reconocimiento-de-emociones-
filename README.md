# 🎭 Sistema de Reconocimiento de Emociones en Tiempo Real

Aplicación web desarrollada con **Django** y modelos de visión por computadora para la detección y clasificación de emociones faciales en tiempo real a través de la cámara web.

---

## 📌 Características Principales

* **Detección de Emociones en Tiempo Real:** Captura el flujo de video del usuario e identifica expresiones faciales (ej. *HAPPY* 😊, *SAD*, *NEUTRAL*).
* **Módulo de Autenticación (`Authentication`):** Registro e inicio de sesión de usuarios para gestionar accesos.
* **Módulo de Evaluación (`Assessment`):** Procesamiento de solicitudes e historial de evaluaciones de detección por usuario.
* **Detector Integrado (`detector de emociones`):** Módulo encargado del procesamiento del modelo de Inteligencia Artificial / Visión por Computadora.
* **Interfaz de Usuario Web:** Vistas dinámicas integradas con plantillas HTML (`templates`) y estilos estáticos (`static`).
* **Base de Datos Relacional:** Configuración ligera mediante `SQLite3` (`db.sqlite3`).

---

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python, Django (`manage.py`)
* **Base de Datos:** SQLite3
* **Visión por Computadora / AI:** OpenCV / DeepFace / TensorFlow / Keras
* **Frontend:** HTML5, CSS3, JavaScript
* **Variables de Entorno:** `python-dotenv` (`.env`)

---

## 📁 Estructura del Proyecto

```text
Reconocimiento-de-emociones/
├── Assessment/            # Módulo de evaluaciones y registros
├── Authentication/        # Módulo de autenticación de usuarios
├── detector de emociones/ # Algoritmo/Modelo de detección
├── pruebas/               # Casos de prueba y scripts de testeo
├── static/                # Archivos estáticos (CSS, JS, imágenes)
├── templates/             # Plantillas HTML de la aplicación
├── .env                   # Variables de entorno
├── db.sqlite3             # Base de datos SQLite
├── manage.py              # Script principal de gestión de Django
└── requirements.txt       # Dependencias del proyecto
