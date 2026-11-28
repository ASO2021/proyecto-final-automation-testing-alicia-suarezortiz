import html
import os
from datetime import datetime

VERDE = "#2e9e5b"
ROJO = "#d64545"
GRIS = "#8a8f98"


def _tubo(estado):
    color = {"passed": VERDE, "failed": ROJO}.get(estado, GRIS)
    nivel = {"passed": 62, "failed": 28}.get(estado, 12)
    y = 118 - nivel
    burbujas = ""
    if estado == "passed":
        burbujas = (
            '<circle class="b b1" cx="26" cy="100" r="3" fill="#fff" opacity=".7"/>'
            '<circle class="b b2" cx="35" cy="108" r="2.2" fill="#fff" opacity=".7"/>'
            '<circle class="b b3" cx="30" cy="104" r="1.8" fill="#fff" opacity=".7"/>'
        )
    return (
        '<svg viewBox="0 0 60 130" width="64" height="140" aria-hidden="true">'
        f'<g clip-path="url(#tubo)"><rect x="0" y="{y}" width="60" height="130" fill="{color}"/>{burbujas}</g>'
        '<path d="M12 6 L12 104 A18 18 0 0 0 48 104 L48 6" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M7 6 H53" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
        '</svg>'
    )


def generar_tubos(resultados, ruta="reports/tubos.html"):
    """resultados: lista de (nombre_del_test, estado, duracion_en_segundos)."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    pasaron = sum(1 for _, e, _ in resultados if e == "passed")
    fallaron = sum(1 for _, e, _ in resultados if e == "failed")
    otros = len(resultados) - pasaron - fallaron
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    tarjetas = ""
    for nombre, estado, dur in resultados:
        corto = nombre.split("::", 1)[-1]
        grupo = nombre.split("::", 1)[0].replace("tests/", "")
        texto = {"passed": "PASSED", "failed": "FAILED"}.get(estado, estado.upper())
        tarjetas += (
            f'<div class="card {estado}">{_tubo(estado)}'
            f'<div class="estado">{texto}</div>'
            f'<div class="nombre">{html.escape(corto)}</div>'
            f'<div class="meta">{html.escape(grupo)} · {dur:.1f}s</div></div>'
        )

    pagina = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Resultados - tubos de ensayo</title>
<style>
:root {{ --bg:#f6f7f9; --card:#ffffff; --txt:#1f2430; --sub:#5d6573; --linea:#dfe3ea; color-scheme: light dark; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#14161b; --card:#1d2027; --txt:#eceff4; --sub:#a3abb8; --linea:#2c303a; }} }}
body {{ margin:0; padding:28px 18px 40px; background:var(--bg); color:var(--txt); font-family:system-ui,Segoe UI,Arial,sans-serif; }}
.wrap {{ max-width:1000px; margin:0 auto; }}
h1 {{ font-size:22px; margin:0 0 4px; }}
.sub {{ color:var(--sub); font-size:14px; margin-bottom:18px; }}
.resumen {{ display:flex; gap:10px; flex-wrap:wrap; margin-bottom:22px; }}
.pill {{ padding:8px 14px; border-radius:999px; font-weight:600; font-size:14px; background:var(--card); border:1px solid var(--linea); }}
.pill.ok {{ color:{VERDE}; }} .pill.mal {{ color:{ROJO}; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(190px,1fr)); gap:14px; }}
.card {{ background:var(--card); border:1px solid var(--linea); border-radius:14px; padding:16px 12px 14px; text-align:center; color:var(--txt); }}
.estado {{ font-size:12px; font-weight:700; letter-spacing:.06em; margin-top:4px; }}
.passed .estado {{ color:{VERDE}; }} .failed .estado {{ color:{ROJO}; }}
.nombre {{ font-size:13px; margin-top:6px; word-break:break-word; }}
.meta {{ font-size:12px; color:var(--sub); margin-top:4px; word-break:break-word; }}
.b {{ animation:sube 2.4s ease-in infinite; }} .b2 {{ animation-delay:.8s; }} .b3 {{ animation-delay:1.5s; }}
@keyframes sube {{ 0% {{ transform:translateY(0); opacity:.7; }} 100% {{ transform:translateY(-34px); opacity:0; }} }}
@media (prefers-reduced-motion: reduce) {{ .b {{ animation:none; }} }}
</style></head><body><div class="wrap">
<svg width="0" height="0" style="position:absolute"><defs><clipPath id="tubo"><path d="M13.5 6 L13.5 104 A16.5 16.5 0 0 0 46.5 104 L46.5 6 Z"/></clipPath></defs></svg>
<h1>Resultados de las pruebas</h1>
<div class="sub">Proyecto Final · Automation Testing · {fecha}</div>
<div class="resumen">
<span class="pill ok">{pasaron} passed</span>
<span class="pill mal">{fallaron} failed</span>
{f'<span class="pill">{otros} otros</span>' if otros else ''}
<span class="pill">{len(resultados)} tests</span>
</div>
<div class="grid">{tarjetas}</div>
</div></body></html>"""
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(pagina)
    return ruta
