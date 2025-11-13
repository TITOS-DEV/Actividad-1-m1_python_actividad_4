normal = 0
express = 0
urgent = 0
print("====BIENVENIDO A LA LOGISTICA DE PAQUETES====")
boxs = int(input("Cuantos paquetes desea registrar: "))
for i in range(boxs):
    name = input("Ingrese el nombre del paquete: ")
    print("1.Normal")
    print("2.Express")
    print("3.Urgente")
    try:
        type_b = int(input("Seleccione el tipo de paquete:"))
    except ValueError:
        print("La opcion es invalida.")
    if type_b == 1:
        normal += 1
        print(f"El paquete {name} se registro exitosamente")
    elif type_b == 2:
        express += 1
        print(f"El paquete {name} se registro exitosamente")
    elif type_b == 3:
        urgent += 1
        print(f"El paquete {name} se registro exitosamente")
    else:
        print("La opcion es incorrecta")

if normal >= 1:
    print(f"Hay {normal} paquetes normales")
if express >= 1:
    print(f"Hay {express} paquetes express")
if urgent >= 1:
    print(f"Hay {urgent} paquetes urgentes")