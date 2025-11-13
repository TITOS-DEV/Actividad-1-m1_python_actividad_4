inventary = []
repeat = int(input("Cuantos productos deseas agregar?: "))

for i in range(repeat):
    product = input("Digite el nombre del producto: ")
    while True:
        try:
            price = float(input("Ingrese el precio unitario: "))
            if price < 0:
                print("El precio no puede ser negativo.")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para el precio (puede ser decimal).")
    while True:
        try:
            amount = int(input("Ingrese la cantidad: "))
            if amount < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero para la cantidad.")
    maturity = input("El producto esta vencio? SI/NO").lower()

    if maturity == "no":
        inventary.append(product)
        print("Prodcuto registrado en el inventario..")
    else:
        print("El producto no es apto para guardar en el inventario")

print("Los productos registrados son: ")
print(inventary)
