# ETAPA 1: BUILDER (Compilación de dependencias nativas)

FROM python:3.12-bookworm AS builder

# Instalamos toolchain C y librerías de desarrollo necesarias para compilar paquetes
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libssl-dev \
    libffi-dev \
    && rm -rf /var/lib/apt/lists/*

# Creamos un entorno virtual aislado para aislar las dependencias compiladas
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt


# ETAPA 2: RUNTIME (Imagen mínima endurecida para producción)

FROM python:3.12-slim-bookworm AS runtime

# Creamos un usuario dedicado sin privilegios de administrador
RUN useradd --create-home --shell /usr/sbin/nologin appuser

# Copiamos ÚNICAMENTE el entorno virtual ya compilado desde la etapa builder
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app
COPY --chown=appuser:appuser app.py .

# Cambiamos al usuario sin privilegios antes de arrancar el servicio
USER appuser
EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]