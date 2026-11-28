from selenium.webdriver.common.by import By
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

    def titulo(self):
        return self.texto(self.TITULO)

    def cantidad_productos(self):
        return len(self.driver.find_elements(*self.PRODUCTOS))

    def agregar_mochila(self):
        self.click(self.BOTON_AGREGAR)

    def quitar_mochila(self):
        self.click(self.BOTON_QUITAR)

    def cantidad_en_carrito(self):
        return int(self.texto(self.BADGE))

    def ir_al_carrito(self):
        self.click(self.CARRITO)

    def logout(self):
        self.click(self.MENU)
        self.esperar_visible(self.LOGOUT)
        self.click(self.LOGOUT)
