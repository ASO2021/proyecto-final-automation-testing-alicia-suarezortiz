import os
import re
import time

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.log = get_logger()

    def capturar(self, accion):
        if os.getenv("PASOS") != "1":
            return
        time.sleep(0.7)
        prueba = os.getenv("PYTEST_CURRENT_TEST", "test").split("::")[-1].split(" ")[0]
        prueba = re.sub(r"[^\w\-]", "_", prueba)
        carpeta = os.path.join("screenshots", "pasos", prueba)
        os.makedirs(carpeta, exist_ok=True)
        numero = len(os.listdir(carpeta)) + 1
        accion = re.sub(r"[^\w\-]", "_", str(accion))[:40]
        self.driver.save_screenshot(os.path.join(carpeta, f"{numero:02d}_{accion}.png"))

    def esperar_visible(self, locator):
        """Espera hasta que el elemento sea visible y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def esperar_url(self, fragmento):
        """Espera hasta que la URL contenga el fragmento indicado."""
        return self.wait.until(EC.url_contains(fragmento))

    def click(self, locator):
        """Espera a que el elemento sea clickeable y hace clic."""
        self.log.info(f"Click en {locator}")
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            self.log.warning(f"Clic interceptado en {locator}, reintentando con JS")
            elemento = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", elemento)
        self.capturar(f"click_{locator[1]}")

    def click_seguro(self, locator, condicion_exito):
        self.click(locator)
        try:
            WebDriverWait(self.driver, 5).until(condicion_exito)
        except TimeoutException:
            self.log.warning(f"Clic sin efecto en {locator}, reintentando con JS")
            elemento = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", elemento)
            self.wait.until(condicion_exito)

    def escribir(self, locator, texto):
        """Limpia el campo y escribe el texto indicado."""
        self.log.info(f"Escribiendo en {locator}")
        campo = self.esperar_visible(locator)
        campo.clear()
        campo.send_keys(texto)
        self.capturar(f"escribir_{locator[1]}")

    def texto(self, locator):
        """Devuelve el texto visible del elemento."""
        return self.esperar_visible(locator).text
