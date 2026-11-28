import csv
import json


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        return [tuple(fila.values()) for fila in csv.DictReader(f)]


def leer_json(ruta):
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)
