from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    BOTON_AGREGAR = (By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']")
    BOTON_QUITAR = (By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']")
    CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")
    BOTON_LOGIN = (By.ID, "login-button")

    def titulo(self):
        return self.texto(self.TITULO)

    def cantidad_productos(self):
        self.esperar_visible(self.TITULO)
        return len(self.driver.find_elements(*self.PRODUCTOS))

    def agregar_mochila(self):
        self.click_seguro(self.BOTON_AGREGAR, EC.visibility_of_element_located(self.BOTON_QUITAR))

    def quitar_mochila(self):
        self.click_seguro(self.BOTON_QUITAR, EC.visibility_of_element_located(self.BOTON_AGREGAR))

    def cantidad_en_carrito(self):
        return int(self.texto(self.BADGE))

    def ir_al_carrito(self):
        self.click_seguro(self.CARRITO, EC.url_contains("cart.html"))

    def logout(self):
        self.click_seguro(self.MENU, EC.visibility_of_element_located(self.LOGOUT))
        self.click_seguro(self.LOGOUT, EC.presence_of_element_located(self.BOTON_LOGIN))
