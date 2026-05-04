import pytest
"""Los decoradores en Python son funciones que “envuelven” a otra para modificar su comportamiento sin tocar su código interno."""

#Fixture. Me permite compartir código entre tests. Es una función que se ejecuta antes de cada test y puede devolver un valor que se puede usar en el test.
@pytest.fixture
def numeros_enteros():
    #Preara dos números enteros para los test. Devuelve una tupla con los números.
    return 8, 2

@pytest.fixture
def numeros_decimales():
    #Preara dos números decimales para los test. Devuelve una tupla con los números.
    return 0.1, 0.2
