#acá va el flujo principal de interacción con el usuario

from calculadora_utils import ingresar_numero, ingresar_operacion
from calculadora_operaciones import sumar, restar, multiplicar, dividir

while True:
    print ("\n-----CALCULADORA-----")

    operacion = ingresar_operacion()

    a = ingresar_numero("Ingresá el primer número: ")
    b = ingresar_numero("Ingresá el segundo número: ")

    match operacion:
        case "+": 
            print ("El resultado es:" , sumar(a,b) )
        
        case "-":
            print ("El resultado es:" , restar(a,b) ) 

        case "*":
            print ("El resultado es:" , multiplicar(a,b) )
        
        case "/":
            try:
                resultado = dividir(a, b)
                print("El resultado es:", resultado)
            except ZeroDivisionError:
                print("Error, no se puede dividir por 0")

    nueva_operacion = input("¿Querés realizar otra operación? (s/n): ").strip().lower()

    if nueva_operacion == "s":
        print("Reiniciando la calculadora...")
    else:
        print("Hasta la próxima!\n")
        break