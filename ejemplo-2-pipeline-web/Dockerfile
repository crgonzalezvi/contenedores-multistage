# ETAPA 1: DEPS (Instalación de herramientas de prueba)
FROM python:3.12-alpine AS deps
WORKDIR /app
RUN pip install --no-cache-dir pytest==8.3.4


# ETAPA 2: TESTER (Quality Gate - Bloquea si hay fallos)
FROM deps AS tester
COPY datos.py test_datos.py ./
# Si alguna prueba unitaria falla, Docker detiene el build inmediatamente
RUN pytest -v


# ETAPA 3: BUILDER (Generación del artefacto estático)
FROM deps AS builder
COPY datos.py generar_sitio.py ./
# Dependencia explícita: obliga a BuildKit a completar 'tester' antes de construir
COPY --from=tester /app/test_datos.py ./
RUN python generar_sitio.py


# ETAPA 4: PRODUCTION (Servidor web sin Python)
FROM nginx:1.27-alpine AS production

# Limpiamos el contenido por defecto y traemos únicamente el artefacto compilado
RUN rm -rf /usr/share/nginx/html/*
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]