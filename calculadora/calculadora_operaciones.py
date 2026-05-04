#aca van las operaciones de la calculadora, definidas cada una en un funcion

def sumar(num1, num2):
    """Devuelve la suma de dos numeros"""
    return num1 + num2

def restar(num1, num2):
    """Devuleve la diferencia de dos numeros"""
    return num1 - num2

def multiplicar(num1, num2):
    """Devuelve el producto de dos numeros - exije que se ingresen numeros, sino lanza un error"""
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise TypeError("Solo se permiten números")
    return num1 * num2

def dividir(num1, num2):
    """Devuelve el cociente de dos numeros"""
    return num1 / num2
