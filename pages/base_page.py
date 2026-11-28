from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.log = get_logger()

    def esperar_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.log.info(f"Click en {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def escribir(self, locator, texto):
        self.log.info(f"Escribiendo en {locator}")
        campo = self.esperar_visible(locator)
        campo.clear()
        campo.send_keys(texto)

    def texto(self, locator):
        return self.esperar_visible(locator).text
