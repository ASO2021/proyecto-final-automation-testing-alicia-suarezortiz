import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.datos import leer_json

datos_checkout = leer_json("datos/checkout.json")


def entrar(driver):
    login = LoginPage(driver)
    login.abrir()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)


@pytest.mark.ui
def test_catalogo_muestra_seis_productos(driver):
    inventario = entrar(driver)
    assert inventario.cantidad_productos() == 6


@pytest.mark.ui
def test_agregar_producto_al_carrito(driver):
    inventario = entrar(driver)
    inventario.agregar_mochila()
    assert inventario.cantidad_en_carrito() == 1


@pytest.mark.ui
def test_carrito_contiene_el_producto(driver):
    inventario = entrar(driver)
    inventario.agregar_mochila()
    inventario.ir_al_carrito()
    assert CartPage(driver).cantidad_items() == 1


@pytest.mark.ui
def test_checkout_completo(driver):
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
    inventario = entrar(driver)
    inventario.logout()
    login = LoginPage(driver)
    assert login.esperar_visible(login.BOTON).is_displayed()
