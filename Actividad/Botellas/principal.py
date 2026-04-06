from botella import Botella
from plastico import Plastico
from vidrio import Vidrio
from base_datos import BaseDatos

bd = BaseDatos()

while True:
    print("------------------------------")
    print("1. Guardar botella de platico")
    print("2. Guardar botella de vidrio")
    print("3. Mostrar")
    print("4. Eliminar")
    print("5. Salir")

    op = input("Seleccione la opcion: ")

    if op == "1":
        capacidad = input("La capacidad de botella: ")
        forma = input("La forma de la botella es: ")
        reutilizar = input("La botella es reutilizable")
        b = Plastico("Plastico",capacidad,forma,reutilizar="reutilizable")
        bd.guardar_datos(b)

    if op == "2":
        capacidad = input("La capacidad de botella: ")
        forma = input("La forma de la botella es: ")
        resistencia = input("La botella es resistente para el calor/frio")
        cierre = input("¿La botella tiene cierre heretico?: si")
        b = Vidrio("Vidrio",capacidad,forma,resistencia="para el calor/frio", cierre="si")
        bd.guardar_datos(b)

    if op =="3":
        bd.ver_datos()

    if op == "4":
        pos = int(input("Pocicion que desea eliminar"))
        bd.eliminar_datos(pos)

    if op == "5":
        break
