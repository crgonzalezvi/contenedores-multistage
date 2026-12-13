import pytest
from datos import calcular_reduccion_porcentaje

def test_calculo_reduccion_estandar():
    assert calcular_reduccion_porcentaje(1000, 50) == 95.0

def test_rechaza_peso_original_cero_o_negativo():
    with pytest.raises(ValueError):
        calcular_reduccion_porcentaje(0, 50)

def test_rechaza_peso_final_mayor_al_original():
    with pytest.raises(ValueError):
        calcular_reduccion_porcentaje(100, 200)