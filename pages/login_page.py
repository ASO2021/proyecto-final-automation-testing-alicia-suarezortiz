from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Pagina de login de SauceDemo."""
    URL = "https://www.saucedemo.com"
    USUARIO = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    BOTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        """Abre la pagina de login de SauceDemo."""
        self.log.info("Abriendo SauceDemo")
        self.driver.get(self.URL)
        self.capturar("pagina_login")

    def login(self, usuario, password):
        """Completa usuario y password y presiona el boton de login."""
        self.escribir(self.USUARIO, usuario)
        self.escribir(self.PASSWORD, password)
        self.click(self.BOTON)

    def mensaje_error(self):
        """Devuelve el mensaje de error mostrado en pantalla."""
        return self.texto(self.ERROR)
