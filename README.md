# Proyecto final - Automation Testing (Alicia Suarez Ortiz)

Framework de automatizacion con Python + Pytest + Selenium + Requests, usando Page Object Model.

- UI: SauceDemo (https://www.saucedemo.com): login con datos desde CSV, catalogo, carrito, checkout con datos desde JSON y logout.
- API: JSONPlaceholder (https://jsonplaceholder.typicode.com): GET, POST, DELETE, 404 y peticion encadenada.

## Estructura

- pages/: Page Objects (login, inventario, carrito, checkout)
- tests/ui/ y tests/api/: tests de interfaz y de API
- datos/: datos de prueba (login.csv, checkout.json)
- utils/: logger y lectores de datos
- conftest.py: driver de Chrome y captura automatica al fallar
- galeria.py: arma galeria.html con las pantallas de cada paso

## Instalacion

    python -m venv venv
    source venv/Scripts/activate
    pip install -r requirements.txt

(En Linux o Mac se activa con: source venv/bin/activate)

## Ejecucion

    pytest                 # todos los tests
    pytest -m ui           # solo UI
    pytest -m api          # solo API
    HEADLESS=1 pytest      # Chrome sin ventana

Resultados: reports/reporte.html, logs/ejecucion.log y screenshots/ (capturas de tests fallidos).

## Ver las pantallas paso a paso

    PASOS=1 pytest -m ui --junitxml=reports/junit.xml
    python galeria.py

Luego abrir galeria.html en el navegador.

## CI

GitHub Actions (.github/workflows/tests.yml) corre los tests en cada push a main y en cada pull request.
Los reportes y la galeria quedan como artefacto descargable llamado "reportes".
