import os
from datetime import datetime, timezone
from datos import COMPARATIVA_IMAGENES, calcular_reduccion_porcentaje

os.makedirs("dist", exist_ok=True)

original = COMPARATIVA_IMAGENES[0]["peso_mb"]
final = COMPARATIVA_IMAGENES[1]["peso_mb"]
ahorro = calcular_reduccion_porcentaje(original, final)
fecha_build = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

filas_html = "".join(
    f"<tr><td>{item['estrategia']}</td><td>{item['peso_mb']} MB</td><td>{item['herramientas_extra']}</td></tr>"
    for item in COMPARATIVA_IMAGENES
)

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Ejemplo 2 · Pipeline Multistage 4 Etapas</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0B1020; color: #E8ECF5; padding: 2.5rem; max-width: 820px; margin: auto; }}
    .badge {{ display: inline-block; padding: 0.25rem 0.65rem; border-radius: 6px; font-size: 0.85rem; background: rgba(79, 140, 255, 0.15); color: #4F8CFF; }}
    .kpi {{ font-size: 2.5rem; font-weight: 800; color: #22D3A6; margin: 0.5rem 0; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 1.5rem; background: #141B2E; border-radius: 10px; overflow: hidden; }}
    th, td {{ padding: 0.9rem 1.2rem; text-align: left; border-bottom: 1px solid #2A3655; }}
    th {{ color: #8A94AD; font-size: 0.85rem; text-transform: uppercase; }}
    .footer {{ margin-top: 1.5rem; font-size: 0.85rem; color: #8A94AD; }}
  </style>
</head>
<body>
  <span class="badge">ETAPA 4 · PRODUCTION (NGINX ALPINE)</span>
  <h1>Portal Analítico Generado en Pipeline Multistage</h1>
  <p>Reducción de tamaño alcanzada en la arquitectura:</p>
  <div class="kpi">{ahorro}% menos almacenamiento</div>

  <table>
    <thead>
      <tr><th>Estrategia</th><th>Tamaño Estimado</th><th>Contenido en Producción</th></tr>
    </thead>
    <tbody>
      {filas_html}
    </tbody>
  </table>

  <p class="footer">
    Validado con <b>pytest</b> (Etapa 2) · Compilado con <b>Python 3.12</b> (Etapa 3) · Servido por <b>Nginx 1.27</b> (Etapa 4).<br>
    Timestamp de compilación: {fecha_build}
  </p>
</body>
</html>"""

with open("dist/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✔ Sitio estático generado exitosamente en /dist/index.html")