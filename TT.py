#Briana Villamizar 96.047.487

import random

tickets = {}

def generar_numero_ticket():
    return random.randint(1000, 9999)

def menu():
    while True:
        print("\nBienvenido al sistema de Tickets Piojis INC\n")
        print("1 - Generar un nuevo Ticket")
        print("2 - Leer un Ticket")
        print("3 - Salir del Sistema")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            alta_ticket()
        elif opcion == "2":
            leer_ticket()
        elif opcion == "3":
            salir()
        else:
            print("Opción no valida.")


def alta_ticket():
    while True:
        print("\n===== ALTA DE TICKET =====\n")
        nombre = input("Ingrese su Nombre: ")
        sector = input("Ingrese su Sector: ")
        asunto = input("Ingrese Asunto: ")
        mensaje = input("Mensaje: ")

        numero = generar_numero_ticket()

        tickets[numero] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "mensaje": mensaje
        }

        print("\n===== TICKET GENERADO =====\n")
        print(f"El Numero Ticket es: {numero}")
        print(f"Nombre  : {nombre}")
        print(f"Sector  : {sector}")
        print(f"Asunto  : {asunto}")
        print(f"Mensaje: {mensaje}")
        
        print("\n¡POR FAVOR no olvide su número de Ticket!")

    
        while True:
            opcion = input("\n¿Desea generar otro ticket? (s/n): ").lower()
            if opcion == "s":
                break
            elif opcion == "n":
                return
            else:
                print("Error, debe ingresar la letra s o n.")

def leer_ticket():
    while True:
        print("\n===== LECTURA DE TICKET =====\n")
        try:
            numero = int(input("Ingrese el número de ticket: "))
        except ValueError:
            print("Debe ingresar un número.")
            continue

        if numero in tickets:
            t = tickets[numero]
            print("\n===== TICKET ENCONTRADO =====\n")
            print(f"Numero Ticket: {numero}")
            print(f"Nombre  : {t['nombre']}")
            print(f"Sector  : {t['sector']}")
            print(f"Asunto  : {t['asunto']}")
            print(f"mensaje: {t['mensaje']}")
        else:
            print("\nEl numero de ticket no fue encontrado")

        
        while True:
            opcion = input("\n¿Desea leer otro ticket? (s/n): ").lower()
            if opcion == "s":
                break
            elif opcion == "n":
                return
            else:
                print("Error, debe ingresar la letra s o n.")

def salir():
    while True:
        confirmacion = input("¿Está seguro que desea salir? (s/n): ").lower()
        if confirmacion == "s":
            print("Sistema cerrado.")
            exit()
        elif confirmacion == "n":
            return
        else:
            print("Error, debe ingresar la letra s o n.")
if __name__ == "__main__":
    menu()