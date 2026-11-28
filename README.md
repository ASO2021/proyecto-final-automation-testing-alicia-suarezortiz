# Proyecto final - Automation Testing (Alicia Suarez Ortiz)

## Proposito

Framework de automatizacion de pruebas que combina pruebas de interfaz (UI) y pruebas de API,
con reportes HTML, capturas de pantalla, logs e integracion continua.

- UI: SauceDemo (https://www.saucedemo.com). Login con datos desde CSV, catalogo, carrito, checkout con datos desde JSON y logout.
- API: JSONPlaceholder (https://jsonplaceholder.typicode.com). GET, POST, DELETE, error 404 y peticion encadenada.

## Tecnologias utilizadas

- Python como lenguaje principal
- Pytest como framework de testing
- Selenium WebDriver para automatizar la interfaz web (Chrome)
- Requests para las pruebas de API
- pytest-html para los reportes HTML
- Page Object Model como patron de diseno
- Git y GitHub para el control de versiones
- GitHub Actions para la integracion continua

## Estructura del proyecto

    pages/          Page Objects: login, inventario, carrito y checkout
    tests/ui/       Tests de interfaz (compras y login)
    tests/api/      Tests de API
    datos/          Datos de prueba: login.csv y checkout.json
    utils/          Logger y lectores de CSV y JSON
    conftest.py     Driver de Chrome y captura automatica cuando un test falla
    galeria.py      Arma galeria.html con las pantallas de cada paso
    pytest.ini      Configuracion de pytest, markers y reporte HTML
    reports/        Reporte HTML generado
    screenshots/    Capturas de los tests fallidos
    logs/           Log de ejecucion
    .github/workflows/tests.yml   Pipeline de GitHub Actions

Para agregar un test nuevo: crear la pagina en pages/ si hace falta y el test en tests/ui/ o tests/api/.

## Como instalar las dependencias

Requisitos: Python 3 y Google Chrome instalados.

    python -m venv venv
    source venv/Scripts/activate
    pip install -r requirements.txt

En Linux o Mac la activacion es: source venv/bin/activate

## Como ejecutar las pruebas

    pytest                 # todos los tests
    pytest -m ui           # solo UI
    pytest -m api          # solo API
    HEADLESS=1 pytest      # Chrome sin ventana (en Linux sin pantalla se activa solo)

## Como interpretar los reportes

- Reporte HTML: reports/reporte.html. Abrirlo con doble clic en el navegador.
  Arriba muestra el total de tests y cuantos pasaron o fallaron.
  Cada fila indica el test, su estado (Passed en verde, Failed en rojo) y su duracion.
  En los tests fallidos, al expandir la fila se ve el error y la captura de pantalla del momento de la falla.
- Capturas: carpeta screenshots/. El nombre incluye el test y la fecha y hora, por ejemplo
  test_logout_20261128_145952.png.
- Log: logs/ejecucion.log. Registra cada paso (abrir el sitio, escribir, clics) y el resultado de cada test,
  con fecha, hora y nivel (INFO o ERROR). Sirve para encontrar en que paso fallo una prueba.
- Galeria paso a paso (opcional):

      PASOS=1 pytest -m ui --junitxml=reports/junit.xml
      python galeria.py

  Luego abrir galeria.html. Muestra la pantalla de cada paso de cada test con su estado.

## Integracion continua

GitHub Actions (.github/workflows/tests.yml) ejecuta los tests en cada push a main y en cada pull request.
El reporte, las capturas, los logs y la galeria quedan como artefacto descargable llamado "reportes"
en la pestana Actions de la ejecucion.
