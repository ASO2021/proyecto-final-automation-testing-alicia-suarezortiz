from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"
    USUARIO = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    BOTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.log.info("Abriendo SauceDemo")
        self.driver.get(self.URL)
        self.capturar("pagina_login")

    def login(self, usuario, password):
        self.escribir(self.USUARIO, usuario)
        self.escribir(self.PASSWORD, password)
        self.click(self.BOTON)

    def mensaje_error(self):
        return self.texto(self.ERROR)
