COMPARATIVA_IMAGENES = [
    {"estrategia": "Single-Stage (Monolítica)", "peso_mb": 980, "herramientas_extra": "Compiladores, pip, caché, tests"},
    {"estrategia": "Multistage (Optimizada)", "peso_mb": 42, "herramientas_extra": "Ninguna (solo artefacto final)"},
]

def calcular_reduccion_porcentaje(peso_original: float, peso_final: float) -> float:
    if peso_original <= 0:
        raise ValueError("El peso original debe ser mayor a cero")
    if peso_final < 0 or peso_final > peso_original:
        raise ValueError("El peso final debe estar entre 0 y el peso original")
    return round(((peso_original - peso_final) / peso_original) * 100, 1)