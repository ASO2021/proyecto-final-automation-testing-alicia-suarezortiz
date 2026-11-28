from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Paginas del checkout: datos del comprador, resumen y confirmacion."""
    NOMBRE = (By.ID, "first-name")
    APELLIDO = (By.ID, "last-name")
    CP = (By.ID, "postal-code")
    CONTINUAR = (By.ID, "continue")
    FINALIZAR = (By.ID, "finish")
    CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, cp):
        """Completa nombre, apellido y codigo postal y continua al resumen."""
        self.esperar_visible(self.NOMBRE)
        self.escribir(self.NOMBRE, nombre)
        self.escribir(self.APELLIDO, apellido)
        self.escribir(self.CP, cp)
        self.click_seguro(self.CONTINUAR, EC.url_contains("checkout-step-two"))

    def finalizar(self):
        """Presiona Finish y confirma que la compra se completo."""
        self.click_seguro(self.FINALIZAR, EC.url_contains("checkout-complete"))

    def mensaje_confirmacion(self):
        """Devuelve el mensaje de confirmacion de la compra."""
        return self.texto(self.CONFIRMACION)
