import logging
import os


def get_logger(nombre="framework"):
    """Devuelve el logger del framework (escribe en consola y en logs/ejecucion.log)."""
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger(nombre)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formato = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        archivo = logging.FileHandler("logs/ejecucion.log", encoding="utf-8")
        archivo.setFormatter(formato)
        consola = logging.StreamHandler()
        consola.setFormatter(formato)
        logger.addHandler(archivo)
        logger.addHandler(consola)
    return logger
