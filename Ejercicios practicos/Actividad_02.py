#Escribe un pequeño script que utilice un bucle para mostrar los primeros 10 números pares. Usa condicionales para validar y mostrar sólo los números pares.
contador = 0

for numero in range(1, 21):
    if numero % 2 == 0:
        print(numero)
        contador += 1
    
    if contador == 10:
        break