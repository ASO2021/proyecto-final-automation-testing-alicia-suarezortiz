import os
import re
from datetime import datetime

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import get_logger

log = get_logger()


@pytest.fixture
def driver():
    opciones = Options()
    opciones.add_argument("--window-size=1366,768")
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--disable-features=PasswordLeakDetection")
    opciones.add_experimental_option("prefs", {"credentials_enable_service": False, "profile.password_manager_enabled": False})
    if os.getenv("HEADLESS") == "1":
        opciones.add_argument("--headless=new")
    driver = webdriver.Chrome(options=opciones)
    log.info("Navegador iniciado")
    yield driver
    driver.quit()
    log.info("Navegador cerrado")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    reporte = outcome.get_result()

    if reporte.when == "call":
        log.info(f"{item.name} -> {reporte.outcome.upper()}")

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            nombre_limpio = re.sub(r"[^\w\-]", "_", item.name)
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta = f"screenshots/{nombre_limpio}_{fecha}.png"
            driver.save_screenshot(ruta)
            log.error(f"Test fallido, captura guardada en {ruta}")

            extras = getattr(reporte, "extras", [])
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
            reporte.extras = extras


resultados = []


def pytest_runtest_logreport(report):
    if report.when == "call" or (report.when == "setup" and (report.failed or report.skipped)):
        resultados.append((report.nodeid, report.outcome, report.duration))


def pytest_sessionfinish(session, exitstatus):
    from utils.tubos import generar_tubos
    generar_tubos(resultados)
