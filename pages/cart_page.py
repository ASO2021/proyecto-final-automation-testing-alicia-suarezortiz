from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    """Pagina del carrito de compras."""
    ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")

    def cantidad_items(self):
        """Devuelve cuantos productos hay en el carrito."""
        self.esperar_url("cart.html")
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.ITEMS))
        except TimeoutException:
            return 0
        return len(self.driver.find_elements(*self.ITEMS))

    def ir_a_checkout(self):
        """Presiona Checkout y confirma que se abrio el primer paso del checkout."""
        self.esperar_url("cart.html")
        self.click_seguro(self.CHECKOUT, EC.url_contains("checkout-step-one"))
