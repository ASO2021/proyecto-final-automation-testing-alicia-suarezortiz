import base64
import glob
import html
import os
import re
import xml.etree.ElementTree as ET

estados = {}
if os.path.exists("reports/junit.xml"):
    for tc in ET.parse("reports/junit.xml").getroot().iter("testcase"):
        nombre = re.sub(r"[^\w\-]", "_", tc.get("name"))
        fallo = tc.find("failure") is not None or tc.find("error") is not None
        estados[nombre] = not fallo

partes = []
total = 0
for carpeta in sorted(glob.glob("screenshots/pasos/*")):
    nombre = os.path.basename(carpeta)
    ok = estados.get(nombre)
    marca = "✅ PASSED" if ok else ("❌ FAILED" if ok is False else "")
    partes.append(f"<h2>{html.escape(nombre)} {marca}</h2><div class='fila'>")
    for img in sorted(glob.glob(os.path.join(carpeta, "*.png"))):
        total += 1
        with open(img, "rb") as f:
            datos = base64.b64encode(f.read()).decode()
        paso = os.path.basename(img)[:-4].replace("_", " ")
        partes.append(
            f"<figure><figcaption>{html.escape(paso)}</figcaption>"
            f"<img src='data:image/png;base64,{datos}'></figure>"
        )
    partes.append("</div>")

pagina = (
    "<html><head><meta charset='utf-8'><title>Pasos del test</title><style>"
    "body{font-family:sans-serif;margin:20px;background:#f4f4f4}"
    "h2{margin-top:40px}.fila{display:flex;flex-wrap:wrap;gap:16px}"
    "figure{margin:0;background:#fff;padding:8px;border-radius:8px;width:480px}"
    "figcaption{font-weight:bold;margin-bottom:6px}img{width:100%}"
    "</style></head><body><h1>Pantallas de cada test, paso por paso</h1>"
    + "".join(partes) + "</body></html>"
)
with open("galeria.html", "w", encoding="utf-8") as f:
    f.write(pagina)
print(f"Listo: {total} capturas en galeria.html")
