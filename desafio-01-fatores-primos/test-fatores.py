from fatores import fatores_primos
import pytest


def test_numero_composto():
    resultado = fatores_primos(630)
    assert resultado == [2, 3, 3, 5, 7]

def test_numero_primo():
    resultado = fatores_primos(13)
    assert resultado == [13]

def test_numero_um():
    resultado = fatores_primos(1)
    assert resultado == []

def test_menor_numero_primo():
    resultado = fatores_primos(2)
    assert resultado == [2]

def test_quadrado_perfeito():
    resultado = fatores_primos(49)
    assert resultado == [7, 7]

def test_numero_zero():
    with pytest.raises(ValueError):
        fatores_primos(0)

def test_numero_negativo():
    with pytest.raises(ValueError):
        fatores_primos(-630)

def test_float_lanca_type_error():
    with pytest.raises(TypeError):
        fatores_primos(1.5)

def test_texto_lanca_type_error():
    with pytest.raises(TypeError):
        fatores_primos("a")

def test_none_lanca_type_error():
    with pytest.raises(TypeError):
        fatores_primos(None)

def test_true_lanca_type():
    with pytest.raises(TypeError):
        fatores_primos(True)

def test_false_lanca_type():
    with pytest.raises(TypeError):
        fatores_primos(False)
