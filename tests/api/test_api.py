import pytest
import requests
from utils.logger import get_logger

BASE = "https://jsonplaceholder.typicode.com"
log = get_logger()


@pytest.mark.api
def test_get_post_existente():
    """GET de un post existente: 200 y estructura JSON correcta."""
    r = requests.get(f"{BASE}/posts/1")
    log.info(f"GET /posts/1 -> {r.status_code}")
    assert r.status_code == 200
    cuerpo = r.json()
    assert cuerpo["id"] == 1
    assert {"userId", "id", "title", "body"} <= cuerpo.keys()


@pytest.mark.api
def test_get_post_inexistente_devuelve_404():
    """GET de un post que no existe devuelve 404 (escenario de error)."""
    r = requests.get(f"{BASE}/posts/99999")
    assert r.status_code == 404


@pytest.mark.api
def test_post_crea_recurso():
    """POST crea un recurso: 201 y el cuerpo devuelve los datos enviados."""
    datos = {"title": "Mi post", "body": "Contenido", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=datos)
    log.info(f"POST /posts -> {r.status_code}")
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["title"] == "Mi post"
    assert "id" in cuerpo


@pytest.mark.api
def test_delete_post():
    """DELETE de un post devuelve 200."""
    r = requests.delete(f"{BASE}/posts/1")
    assert r.status_code == 200


@pytest.mark.api
def test_encadenado_usuario_y_sus_posts():
    """Encadenado: obtiene un usuario y luego sus posts usando su id."""
    usuario = requests.get(f"{BASE}/users/1")
    assert usuario.status_code == 200
    id_usuario = usuario.json()["id"]

    posts = requests.get(f"{BASE}/posts", params={"userId": id_usuario})
    assert posts.status_code == 200
    assert len(posts.json()) > 0
    assert all(p["userId"] == id_usuario for p in posts.json())
