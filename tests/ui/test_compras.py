import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.datos import leer_json

datos_checkout = leer_json("datos/checkout.json")


def entrar(driver):
    """Abre SauceDemo, inicia sesion con un usuario valido y devuelve el inventario."""
    login = LoginPage(driver)
    login.abrir()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)


@pytest.mark.ui
def test_catalogo_muestra_seis_productos(driver):
    """Tras iniciar sesion, el catalogo muestra los 6 productos."""
    inventario = entrar(driver)
    assert inventario.cantidad_productos() == 6


@pytest.mark.ui
def test_agregar_producto_al_carrito(driver):
    """Agregar un producto actualiza el contador del carrito a 1."""
    inventario = entrar(driver)
    inventario.agregar_mochila()
    assert inventario.cantidad_en_carrito() == 1


@pytest.mark.ui
def test_carrito_contiene_el_producto(driver):
    """El producto agregado aparece dentro del carrito."""
    inventario = entrar(driver)
    inventario.agregar_mochila()
    inventario.ir_al_carrito()
    assert CartPage(driver).cantidad_items() == 1


@pytest.mark.ui
def test_checkout_completo(driver):
    """Flujo completo: producto, carrito, datos del comprador y compra finalizada."""
    inventario = entrar(driver)
    inventario.agregar_mochila()
    inventario.ir_al_carrito()
    CartPage(driver).ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_datos(**datos_checkout)
    checkout.finalizar()
    assert "Thank you" in checkout.mensaje_confirmacion()


@pytest.mark.ui
def test_logout(driver):
    """Cerrar sesion devuelve a la pagina de login."""
    inventario = entrar(driver)
    inventario.logout()
    login = LoginPage(driver)
    assert login.esperar_visible(login.BOTON).is_displayed()
