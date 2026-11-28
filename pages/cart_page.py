from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")

    def cantidad_items(self):
        self.wait.until(EC.url_contains("cart.html"))
        return len(self.driver.find_elements(*self.ITEMS))

    def ir_a_checkout(self):
        self.wait.until(EC.url_contains("cart.html"))
        self.click_seguro(self.CHECKOUT, EC.url_contains("checkout-step-one"))
