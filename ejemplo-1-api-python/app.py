import os
import shutil
import getpass
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from cryptography.fernet import Fernet

app = FastAPI(title="API Segura Multistage")

@app.get("/", response_class=HTMLResponse)
def estado_contenedor():
    # Verificamos en tiempo real qué herramientas existen dentro del contenedor en ejecución
    tiene_gcc = shutil.which("gcc") is not None
    tiene_pip = shutil.which("pip") is not None
    tiene_apt = shutil.which("apt-get") is not None
    usuario = getpass.getuser()

    # Prueba funcional de la librería compilada (cryptography)
    clave = Fernet.generate_key()
    token = Fernet(clave).encrypt(b"Datos protegidos en produccion").decode()

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Ejemplo 1 · API Python Multistage</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0B1020; color: #E8ECF5; padding: 2.5rem; max-width: 760px; margin: auto; }}
    .card {{ background: #141B2E; border: 1px solid #2A3655; border-radius: 12px; padding: 1.5rem; margin-top: 1.5rem; }}
    .ok {{ color: #22D3A6; font-weight: bold; }}
    .badge {{ display: inline-block; padding: 0.25rem 0.65rem; border-radius: 6px; font-size: 0.85rem; background: rgba(34, 211, 166, 0.15); color: #22D3A6; }}
    code {{ background: #090D1A; padding: 0.2rem 0.45rem; border-radius: 4px; color: #F5A524; }}
  </style>
</head>
<body>
  <span class="badge">ETAPA RUNTIME · PRODUCCIÓN</span>
  <h1>API FastAPI en Contenedor Multistage</h1>
  <p>Esta aplicación compiló sus extensiones nativas en la etapa <code>builder</code> y se trasladó limpia a <code>python:3.12-slim</code>.</p>

  <div class="card">
    <h3>Auditoría de Seguridad del Contenedor</h3>
    <ul>
      <li><b>Usuario activo:</b> <span class="ok">{usuario}</span> (ejecución sin privilegios root)</li>
      <li><b>Compilador gcc presente:</b> <span class="ok">{tiene_gcc}</span></li>
      <li><b>Gestor pip disponible:</b> <span class="ok">{tiene_pip}</span></li>
      <li><b>Gestor de paquetes apt presente:</b> <span class="ok">{tiene_apt}</span></li>
    </ul>
  </div>

  <div class="card">
    <h3>Prueba de Librería Compilada (cryptography)</h3>
    <p>Token cifrado generado en vivo: <br><code>{token[:48]}...</code></p>
  </div>
</body>
</html>"""