#Solicitar datos al usuario - Entrada de datos
nombre = input("Cual es tu nombre?")
edad = int(input ("Cual es tu edad?"))
profesion = input("Cual es tu profesion?")

#Validar datos - Procesamiento de datos
while edad < 0:
    print("Por favor, ingrese una edad valida")
    edad = int(input("Cual es tu edad?"))

    #Mensaje de bienvenida - Salida de datos
    print (f"Bienvenido/a {nombre}, gracias por registrarte")
