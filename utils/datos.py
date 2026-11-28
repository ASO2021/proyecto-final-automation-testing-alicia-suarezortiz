import csv
import json


def leer_csv(ruta):
    """Lee un CSV y devuelve una lista de tuplas, una por fila de datos."""
    with open(ruta, newline="", encoding="utf-8") as f:
        return [tuple(fila.values()) for fila in csv.DictReader(f)]


def leer_json(ruta):
    """Lee un archivo JSON y devuelve su contenido."""
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)
