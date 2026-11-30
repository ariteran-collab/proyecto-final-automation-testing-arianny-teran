# Proyecto Final - Automation Testing 🚀

Framework de automatización de pruebas **End-to-End (E2E)** y **API** desarrollado en Python con **Playwright** y **Pytest**. El proyecto implementa el patrón de diseño **Page Object Model (POM)**, pruebas basadas en datos (**Data-Driven Testing** con CSV y JSON), generación de reportes HTML, registro de logs y captura automática de pantallas.

## 📋 Requisitos Previos

* **Python 3.10+**
* **pip** (gestor de paquetes de Python)

## ⚙️ Instalación y Configuración

1. **Clona el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd proyecto-final-automation-testing-arianny-teran
   ```

2. **Crea y activa un entorno virtual (recomendado):**
   * En Windows:
     ```powershell
     py -m venv venv
     .\venv\Scripts\activate
     ```
   * En Linux/Mac:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instala las dependencias del proyecto:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Instala los navegadores de Playwright:**
   ```bash
   playwright install
   ```

## ▶️ Ejecución de las Pruebas

El archivo `pytest.ini` ya está configurado con `addopts = -v` y `testpaths = test`, por lo que puedes ejecutar los comandos directamente desde la raíz:

* **Ejecutar toda la suite de pruebas (UI + API):**
  ```bash
  py -m pytest
  ```

* **Ejecutar viendo el navegador en pantalla (`--headed`):**
  ```bash
  py -m pytest --headed
  ```

* **Ejecutar solo las pruebas de UI:**
  ```bash
  py -m pytest test/ui
  ```

* **Ejecutar solo las pruebas de API:**
  ```bash
  py -m pytest test/api
  ```

* **Generar un reporte visual en formato HTML:**
  ```bash
  py -m pytest --html=report.html
  ```

## 🧪 Cobertura de Pruebas

### Pruebas de Interfaz de Usuario (UI - E2E)
* **Login (`test_login.py`):** Validación de inicio de sesión exitoso y manejo de credenciales inválidas mediante parametrización con datos externos (`login_data.csv`).
* **Inventario (`test_inventory.py`):** Interacción con el catálogo y selección/agregado de productos al carrito.
* **Checkout (`test_checkout.py`):** Flujo completo de compra y finalización de orden utilizando datos de usuario (`user_data.json`).

### Pruebas de API
* **ReqRes API (`test_reqres_api.py`):** Validación de endpoints, códigos de estado HTTP y estructura de respuestas.

## 📁 Estructura del Proyecto

```text
proyecto-final-automation-testing-arianny-teran/
├── data/                        # Datos externos para Data-Driven Testing
│   ├── login_data.csv           # Sets de datos para pruebas de login
│   └── user_data.json           # Datos de usuario para el flujo de checkout
├── pages/                       # Page Object Model (POM)
│   ├── cart_page.py             # Mapeo y acciones de la página del carrito
│   ├── checkout_page.py         # Mapeo y acciones del proceso de compra
│   ├── inventory_page.py        # Mapeo y acciones del catálogo de productos
│   └── login_page.py            # Mapeo y acciones de la pantalla de login
├── screenshots/                 # Capturas de pantalla generadas durante la ejecución
├── test/                        # Suites de pruebas automatizadas
│   ├── api/
│   │   └── test_reqres_api.py   # Pruebas automatizadas de API (ReqRes)
│   └── ui/
│       ├── test_checkout.py     # Casos de prueba del proceso de checkout
│       ├── test_inventory.py    # Casos de prueba de inventario y productos
│       └── test_login.py        # Casos de prueba de inicio de sesión
├── utils/                       # Utilidades y configuración transversal
│   ├── driver_factory.py        # Inicialización y configuración del navegador/driver
│   └── logger.py                # Configuración del sistema de registro de logs
├── conftest.py                  # Fixtures globales de Pytest y hooks de reportes/capturas
├── pytest.ini                   # Configuración de ejecución de Pytest
├── requirements.txt             # Dependencias del proyecto
└── README.md                    # Documentación del proyecto
```

## 🛠️ Tecnologías Utilizadas

* **[Python](https://python.org)** - Lenguaje de programación principal.
* **[Playwright](https://playwright.dev)** - Automatización de navegadores web.
* **[Pytest](https://pytest.org)** - Framework de ejecución y aserciones de pruebas.
* **[Pytest-HTML](https://readthedocs.io)** - Generación de reportes de ejecución.
* **[Pandas](https://pydata.org)** - Lectura y procesamiento de archivos CSV para pruebas parametrizadas.
* **[Requests](https://readthedocs.io)** *(o librería HTTP utilizada)* - Consumo y validación de servicios REST API.

## ✍️ Autor

* **Arianny Teran** - *QA Automation*