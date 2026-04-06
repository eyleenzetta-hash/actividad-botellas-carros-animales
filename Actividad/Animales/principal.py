from animal import Animal
from caballo import Caballo
from cocodrilo import Cocodrilo
from peses import Pez
from escarabajo import Escarabajo
from pato import Pato
from base_datos import Base_datos

bd = Base_datos()

while True:
    print("-----------------------")
    print("1. Guardar animal caballo")
    print("2. Guardar animal cocodrilo")
    print("3. Guardar animal pez")
    print("4. Guardar animal escarabajo")
    print("5. Guardar animal pato")
    print("6. Mostrar")
    print("7. Eliminar")
    print("8. Salir")
    
    op = input("Seleccione la opcion")

    if op == "1":
        nombre = input("Nombre del animal: ")
        habitad = input("Haditad del animal: ")
        tamaño = input("Tamaño del animal: ")
        interaccion_social = input("Los caballos suelen ser sociable com los humanos")
        b = Caballo("Caballo", nombre, habitad, tamaño, interaccion_social="sociable con los humanos")
        bd.guardar_datos(b)

    if op == "2":
        nombre = input("Nombre del animal: ")
        habitad = input("Haditad del animal: ")
        tamaño = input("Tamaño del animal: ")
        alimentarse = input("Los cocodrilos suelen ser carniboros ")
        b = Cocodrilo("Cocodrilo", nombre, habitad, tamaño, alimentarse="carniboros")
        bd.guardar_datos(b)

    if op == "3":
        nombre = input("Nombre del animal: ")
        habitad = input("Haditad del animal: ")
        tamaño = input("Tamaño del animal: ")
        sueño = input("Los peses suelen dormir con los ojos abiertos ")
        b = Pez("Pez", nombre, habitad, tamaño, sueño="con los ojos abiertos")
        bd.guardar_datos(b)

    if op == "4":
        nombre = input("Nombre del animal: ")
        habitad = input("Haditad del animal: ")
        tamaño = input("Tamaño del animal: ")
        adaptacion = input("Los escarabajos rinocerontes se adapatan en cualquier entorno")
        b = Escarabajo("Escarabajo", nombre, habitad, tamaño, adaptacion="adaptan en cualquier entorno")
        bd.guardar_datos(b)

    if op == "5":
        nombre = input("Nombre del animal: ")
        habitad = input("Haditad del animal: ")
        tamaño = input("Tamaño del animal: ") 
        moverse = input("Los patos se mueven de manera terrestre y acuatica ")
        b = Pato("Pato", nombre, habitad, tamaño, moverse="terrestre y acuatica")
        bd.guardar_datos(b)

    if op == "6":
        bd.ver_datos()

    if op == "7":
        pos = int(input("Posicion que desea elimina: "))
        bd.eliminar_datos.pop(pos)             

    if op == "8":
        break    