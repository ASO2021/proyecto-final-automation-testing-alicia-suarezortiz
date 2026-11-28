import os
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.log = get_logger()

    def pausa(self):
        """Pausa opcional para ver los pasos en pantalla (variable PAUSA)."""
        time.sleep(float(os.getenv("PAUSA", "0")))

    def esperar_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.pausa()
        self.log.info(f"Click en {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def click_seguro(self, locator, esperado):
        """Click normal. Si no pasa lo esperado, reintenta con JavaScript."""
        self.pausa()
        self.log.info(f"Click en {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        try:
            WebDriverWait(self.driver, 4).until(esperado)
        except TimeoutException:
            self.log.warning(f"El click no tuvo efecto, reintento con JS en {locator}")
            elemento = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", elemento)
            self.wait.until(esperado)

    def escribir(self, locator, texto):
        self.pausa()
        self.log.info(f"Escribiendo en {locator}")
        campo = self.esperar_visible(locator)
        campo.clear()
        campo.send_keys(texto)

    def texto(self, locator):
        return self.esperar_visible(locator).text
