import pytest
from calculadora.calculadora_operaciones import sumar, restar, multiplicar, dividir
#suma

@pytest.mark.smoke
@pytest.mark.parametrize("a,b,resultado", [
    (8, 2, 10),
    (2, 3, 5),
    (-2, -3, -5),
    (0.1, 0.2, pytest.approx(0.3)),
])
def test_sumar(a, b, resultado):
    assert sumar(a, b) == resultado

@pytest.mark.exception
def test_sumar_error():
    #valida que la suma de un numero y una letra genere un error
    with pytest.raises(TypeError):
        sumar("a", 2)

#resta

@pytest.mark.smoke
@pytest.mark.parametrize("a,b,resultado", [
    (8, 2, 6),
    (5, 3, 2),
    (-2, -3, 1),
    (0.1, 0.2, pytest.approx(-0.1)),
])
def test_restar(a, b, resultado):
    assert restar(a, b) == resultado

@pytest.mark.exception
def test_restar_error():
    #valida que la resta de un numero y una letra genere un error
    with pytest.raises(TypeError):
        restar("a", 3)

#multiplicacion

@pytest.mark.smoke
def test_multiplicar_enteros(numeros_enteros):
    #valida que la multiplicacion de dos numeros positivos sea correcta
    a, b = numeros_enteros
    assert multiplicar(a, b) == 16

@pytest.mark.smoke
def test_multiplicar_decimales(numeros_decimales):
    #valida que la multiplicacion de dos numeros decimales sea correcta
    a, b = numeros_decimales
    assert multiplicar(a, b) == pytest.approx(0.02)

@pytest.mark.exception
def test_multiplicar_error():
    #valida que la multiplicacion de un numero y una letra genere un error
    with pytest.raises(TypeError):
        multiplicar("a", 4)    

#division

@pytest.mark.smoke
def test_dividir_enteros(numeros_enteros):
    #valida que la division de dos numeros positivos sea correcta
    a, b = numeros_enteros
    assert dividir(a, b) == 4

@pytest.mark.smoke
def test_dividir_decimales(numeros_decimales):
    #valida que la division de dos numeros decimales sea correcta
    a, b = numeros_decimales
    assert dividir(a, b) == pytest.approx(0.5)

@pytest.mark.exception
def test_dividir_error():
    #valida que la division de un numero y una letra genere un error
    with pytest.raises(TypeError):
        dividir("a", 5)

@pytest.mark.exception
def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)

