# Proyecto Final - Framework de Automatización de Pruebas

Framework de pruebas automatizadas en Python que combina pruebas de UI (Selenium) y de API (Requests), con reportes HTML, capturas de pantalla automáticas y logging.

## Propósito
Automatizar pruebas sobre un sitio demo y una API pública:
- **UI:** [SauceDemo](https://www.saucedemo.com) (login, catálogo, carrito, checkout, logout).
- **API:** [JSONPlaceholder](https://jsonplaceholder.typicode.com) (GET, POST, DELETE y peticiones encadenadas).

## Tecnologías
- Python 3
- Pytest
- Selenium WebDriver
- Requests
- pytest-html (reportes)
- Git y GitHub
- GitHub Actions (CI)

## Estructura del proyecto
```
├── .github/workflows/tests.yml   # Ejecución automática en GitHub Actions
├── datos/                        # Datos de prueba (CSV y JSON)
│   ├── login.csv
│   └── checkout.json
├── pages/                        # Page Object Model
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                       # Pruebas de interfaz
│   └── api/                      # Pruebas de API
├── utils/                        # Logger, lectura de datos y reporte de tubos
├── reports/                      # Reportes HTML
├── screenshots/                  # Capturas de tests fallidos
├── logs/                         # Registro de ejecución
├── conftest.py                   # Fixture del navegador y capturas
└── pytest.ini                    # Configuración de pytest
```

## Instalación
```
git clone https://github.com/ASO2021/proyecto-final-automation-testing-alicia-suarezortiz.git
cd proyecto-final-automation-testing-alicia-suarezortiz
python -m venv venv
```
Activar el entorno virtual:
- Windows: `venv\Scripts\activate`
- Linux/Mac: `source venv/bin/activate`

Instalar las dependencias:
```
pip install -r requirements.txt
```
Se necesita tener Google Chrome instalado.

## Cómo ejecutar las pruebas
- Todas las pruebas: `pytest`
- Solo UI: `pytest -m ui`
- Solo API: `pytest -m api`
- Un archivo: `pytest tests/ui/test_login.py`

Para correr sin abrir la ventana del navegador (modo headless):
- Windows (PowerShell): `$env:HEADLESS="1"; pytest`
- Linux/Mac: `HEADLESS=1 pytest`

Para ver los pasos más despacio con el navegador abierto, se puede agregar una pausa en segundos:
- Windows (PowerShell): `$env:PAUSA="1"; pytest tests/ui -s`

## Cómo interpretar los reportes
- `reports/reporte.html`: lista cada test con su estado (passed/failed) y su duración. Los tests fallidos incluyen una captura de pantalla.
- `reports/tubos.html`: vista visual de los resultados. Cada test es un tubo de ensayo: verde con burbujas si pasó, rojo si falló.
- `screenshots/`: capturas guardadas automáticamente al fallar un test. El nombre incluye el test y la fecha y hora.
- `logs/ejecucion.log`: pasos clave de la ejecución, útil para depurar.
- En GitHub Actions, los reportes se descargan desde la sección **Artifacts** de cada ejecución.

## Casos de prueba

**UI (SauceDemo)**
- Login con datos desde CSV (válido, usuario bloqueado, usuario falso, clave incorrecta).
- El catálogo muestra 6 productos.
- Agregar un producto al carrito.
- El carrito contiene el producto.
- Checkout completo con datos desde JSON.
- Logout.

**API (JSONPlaceholder)**
- GET de un post existente (status y estructura del JSON).
- GET de un post inexistente (404).
- POST para crear un recurso (201).
- DELETE de un post.
- Peticiones encadenadas: se obtiene un usuario y con su id se consultan sus posts.

## Independencia de las pruebas
Cada test abre y cierra su propio navegador, así que la falla de uno no afecta a los demás.
