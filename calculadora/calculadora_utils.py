def ingresar_operacion():
    """Pide al usuario que ingrese una operación y la valida."""
   
    operacion_valida = {
        "+" : "sumar",
        "-" : "restar",
        "*" : "multiplicar",
        "/" : "dividir"
        }
    
    while True:
        print ("\n¿Qué operación querés realizar?")
        operacion = input("Ingresá +, -, *, /\n")

        try:
            operacion_valida[operacion]
            return operacion
        except KeyError:
            print ("Por favor, elegí una operación válida.")

    return operacion


def ingresar_numero(mensaje):
    """Pide al usuario que ingrese un número y lo devuelve como un float."""
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Por favor, ingresá un número válido.")

