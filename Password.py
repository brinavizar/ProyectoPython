#Briana Villamizar 96.047.487

import random
import string

def generar_contraseña(opcion, longitud):
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = string.punctuation

    if opcion == 1:
        chars = letras
    elif opcion == 2:
        chars = numeros
    elif opcion == 3:
        chars = letras + numeros
    elif opcion == 4:
        chars = letras + numeros + simbolos
    else:
        return None

    contraseña = ""
    for _ in range(longitud):
        contraseña += random.choice(chars)
    return contraseña


while True:
    print("\n=========     BIENVENIDO    =========")
    print("====== Generador de Contraseñas ======\n")
    print("1. Solo Letras.")
    print("2. Solo Números.")
    print("3. Letras y Números.")
    print("4. Letras, Números y Símbolos.")
    print("0. Salir.")
    
    opcion = int(input("\nIngrese opción: "))

    if opcion == 0:
        print("Generador de Contraseñas Cerrado!")
        break

    longitud = int(input("Longitud de la contraseña: "))
    resultado = generar_contraseña(opcion, longitud)

    if resultado:
        print("\nTu contraseña es:", resultado)
    else:
        print("Opción inválida")
