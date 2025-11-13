print("====BIENVENIDO A LA ZONA DE FACTURACIÓN===")
quantity = int(input("Cuantas facturas deseas ingresar: "))
total_facture = 0
for i in range(quantity):
    name_client = input("Dijite el nombre del cliente: ")
    while True:
        try:
            value = float(input("Ingrese el precio de la factura: "))
            if value < 0:
                print("El precio no puede ser negativo.")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para el precio (puede ser decimal).")
    print("====================")
    print("1.Normal")
    print("2.Premium")
    while True:
        try:
            type = float(input("Ingrese el tipo de factura: "))
            if type < 0 or type > 2:
                print("El tipo esta entre 1 y 2.")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entre 1 y 2 para el precio (puede ser decimal).")
    if type == 1:
        desc = value*0.05
        print("Usted obtiene un 5% de descuento en el valor de su factura.")
        print(f"El total de su factura es {value-desc}")
        total_facture += value 
    elif type == 2:
        desc = value*0.10
        print("Usted obtiene un 10% de descuento en el valor de su factura.")
        print(f"El total de su factura es {value-desc}")
        total_facture += value 


print(f"La suma total de sus facturas es {total_facture} ")
