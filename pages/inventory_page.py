from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Pagina del catalogo de productos (inventario) de SauceDemo."""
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
        """Devuelve el titulo de la pagina (por ejemplo 'Products')."""
        return self.texto(self.TITULO)

    def cantidad_productos(self):
        """Devuelve cuantos productos se muestran en el catalogo."""
        self.esperar_visible(self.TITULO)
        return len(self.driver.find_elements(*self.PRODUCTOS))

    def agregar_mochila(self):
        """Agrega la mochila al carrito y confirma que el boton cambio a 'Remove'."""
        self.click_seguro(self.BOTON_AGREGAR, EC.visibility_of_element_located(self.BOTON_QUITAR))

    def quitar_mochila(self):
        """Quita la mochila del carrito y confirma que el boton volvio a 'Add to cart'."""
        self.click_seguro(self.BOTON_QUITAR, EC.visibility_of_element_located(self.BOTON_AGREGAR))

    def cantidad_en_carrito(self):
        """Devuelve el numero que muestra el icono del carrito."""
        return int(self.texto(self.BADGE))

    def ir_al_carrito(self):
        """Hace clic en el carrito y confirma que se abrio la pagina del carrito."""
        self.click_seguro(self.CARRITO, EC.url_contains("cart.html"))

    def logout(self):
        """Abre el menu lateral y cierra la sesion."""
        self.click_seguro(self.MENU, EC.visibility_of_element_located(self.LOGOUT))
        self.click_seguro(self.LOGOUT, EC.presence_of_element_located(self.BOTON_LOGIN))
