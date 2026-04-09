

import random


numero_secreto = random.randint(1, 101)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("bienvenido al juego de adivinanza")

while not adivinado:
   

   
    if not cant_intentos < cant_max_intentos:
        print("lo siento, has agotado tus intentos. el numero secreto era: ", numero_secreto)
        break

    entrada = input("introduce un numero del 1 al 100: ")
    numero = int(entrada)

   
    if numero == numero_secreto:
        print("felicitaciones has adivinado el numero secreto")
        adivinado = True
    elif numero <  numero_secreto:
        print("el numero es mayor al ingresado")
    else:
        print("el numero es menor al ingresado")

    cant_intentos += 1



