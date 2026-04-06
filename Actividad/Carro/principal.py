from carro import Carro
from deportivo import Deportivo
from furgoneta import Furgoneta
from volqueta import Volqueta
from base_datos import Base_datos

bd = Base_datos()

while True:
    print("-----------------------------")
    print("1. Guardar Carro deportivo")
    print("2. Guardad carro tipo furgoneta")
    print("3. Guardar carro tipo volqueta")
    print("4. Mostrar")
    print("5. Eliminar")
    print("6. Salir")

    op = input("Selaccion la opcion: ")   

    if op == "1":
        color = input("color: ")
        numero_puertas = input("Numero de puetas: ")
        capacidad_pasajeros = input("Capacidad de pasajeros es: ")
        arranque = input("El arranque del carro es automatico ")
        climatizacion = input("La climatizacion del carro es moderna ")
        b = Deportivo("Deportivo", color, numero_puertas, capacidad_pasajeros, arranque="automatco", climatizacion="moderna")
        bd.guardar_datos(b)

    if op == "2":
        color = input("Color:")
        numero_puertas = input("Numero de puetas: ")
        capacidad_pasajeros = input("Capacidad de pasajeros: ")
        sistema_ventanas = input("La forgoneta tiene ventanas protegidas ")
        b = Furgoneta("Furgoneta", color, numero_puertas, capacidad_pasajeros, sistema_ventanas="ventanas protegidas")
        bd.guardar_datos(b)

    if op == "3":
        color = input("Color: ")
        numero_puertas = input("Numero de puertas: ")
        capacidad_pasajeros = input("Capacidad de pasejeros:")
        luces = input("La volqueta tiene lices delanteras, traceras y a los costados")
        b = Volqueta("Volqueta", color, numero_puertas, capacidad_pasajeros, luces="luces delanteras, taceras y a los costados")
        bd.guardar_datos(b)

    if op == "4":
        bd.ver_datos(b)  

    if op == "5":
        pos = int(input("Posicion que desea eliminar: "))
        bd.eliminar_datos(pos)

    if op == "6":
        break    
