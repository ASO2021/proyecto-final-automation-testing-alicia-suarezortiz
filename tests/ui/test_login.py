import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_csv

casos_login = leer_csv("datos/login.csv")


@pytest.mark.ui
@pytest.mark.parametrize("usuario,password,debe_entrar", casos_login)
def test_login_con_datos_csv(driver, usuario, password, debe_entrar):
    """Login parametrizado con datos del CSV: casos validos (entra) e invalidos (error)."""
    login = LoginPage(driver)
    login.abrir()
    login.login(usuario, password)

    if debe_entrar == "si":
        assert InventoryPage(driver).titulo() == "Products"
    else:
        assert "Epic sadface" in login.mensaje_error()
