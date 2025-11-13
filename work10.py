print("====BIENVENIDO A LA EVALUACION DE EMPLEADOS====")
while True:
        try:
            quantity = int(input("Ingrese el numero de empleados: "))
            if quantity < 0 :
                print("El numero de empleados debe ser mayor a 0")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la cantidad de empleados.")
for i in range(quantity):
    name = input("Dijite el nombre del empleado: ")
    print("===VENTAS DEL MES===")
    while True:
        try:
            sell = float(input("Ingrese la venta numero 1: "))
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
            continue
        break
    while True:
        try:
            sell2 = float(input("Ingrese la venta numero 2: "))
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
            continue
        break
    while True:
        try:
            sell3 = float(input("Ingrese la venta numero 3: "))
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
            continue
        break
    average = (sell+sell2+sell3)/3
    if average >= 6:
        print(f"{name} su rendimiento es Excelente!! Sigue asi!!")
    elif average >= 3 and average <= 5.9:
        print(f"{name} su calificacion es buena! Puedes seguir mejorando")
    elif average < 2.9:
        print(f"{name} su calificacion es baja! Debes subir tu nivel")
    