"""
Programa Sistema de mensajes de error narrados en voz alta.
configurable para decidir si se quiere que lea los mensajes de error o no.
"""

import pyttsx3 # pip install pyttsx3

leer_mensajes = True  # Variable para controlar si se leen los mensajes de error

def narrar_texto(msg):
    if leer_mensajes:
        motor = pyttsx3.init()
        motor.say(msg)
        motor.runAndWait()
    else:
        print(msg)


def narrar_funcion(func):
    def sol_texto():
        texto = input("  Texto para convertir a voz: ")
        narrar_texto(texto)

    return sol_texto

def configuracion():
    global leer_mensajes
    print("\n=== Configuración ===")
    print("1. Activar mensajes narrados")
    print("2. Desactivar mensajes narrados")
    opcion = input("Elige una opción (1/2): ")
    if opcion == "1":
        leer_mensajes = True
        narrar_texto("Mensajes narrados activados.")
    elif opcion == "2":
        leer_mensajes = False
        narrar_texto("Mensajes narrados desactivados.")
    else:
        narrar_texto("Opción no válida, por favor elige 1 o 2.")
        configuracion()


def menu():
    print("\n                     === MENÚ ===                        \n")
    print("                   1. Narrar texto")
    print("                   2. Configuración")
    print("                   3. Salir")
    print("=========================================================")
    opcion = input("Opción: ")
    if opcion == "1":
            narrar_funcion(func=None)
    elif opcion == "2":
         configuracion()
    elif opcion == "3":
         exit()
    else:
        narrar_texto("Opción no válida, por favor elige 1, 2 o 3.")
        return menu()


def main():
    global leer_mensajes
    while True:
        if leer_mensajes:
            menu()
        else:
            print("Los mensajes de error no se están leyendo.")
        opcion = input("¿Desea cambiar la configuración? (s/n): ")
        if opcion.lower() == "s":
            leer_mensajes = not leer_mensajes
            estado = "activados" if leer_mensajes else "desactivados"
            print(f"Mensajes narrados {estado}.")
            if leer_mensajes:
                narrar_texto(f"Mensajes narrados {estado}.")
            

if __name__ == "__main__":
    main()