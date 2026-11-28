from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    NOMBRE = (By.ID, "first-name")
    APELLIDO = (By.ID, "last-name")
    CP = (By.ID, "postal-code")
    CONTINUAR = (By.ID, "continue")
    FINALIZAR = (By.ID, "finish")
    CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, cp):
        self.esperar_visible(self.NOMBRE)
        self.escribir(self.NOMBRE, nombre)
        self.escribir(self.APELLIDO, apellido)
        self.escribir(self.CP, cp)
        self.click(self.CONTINUAR)

    def finalizar(self):
        self.click(self.FINALIZAR)

    def mensaje_confirmacion(self):
        return self.texto(self.CONFIRMACION)
