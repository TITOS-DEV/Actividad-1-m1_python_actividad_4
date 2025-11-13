open_rooms = 0
close_rooms = 0
rooms_check = []
print("===BIENVENIDO AL HOTEL===")
while True:
        try:
            quantity = int(input("Ingrese el numero de habitaciones: "))
            if quantity < 0 :
                print("El numero de habitaciones debe ser mayor a 0")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la cantidad de habitaciones.")

for i in range(quantity):
    while True:
        try:
            number_room = int(input("Ingrese el numero de la habitacion: "))
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la habitacion")
            continue
        break
    print("=================================")
    while True:
        try:
            state = input("La habitacion se encuentra ocupada?: SI/NO ").lower()
            if state == "si":
                print("Perfecto la habitacion se ha registrado")
                close_rooms += 1
            elif state == "no":
                print("Perfecto la habitacion se ha registrado")
                open_rooms += 1
                rooms_check.append(number_room)
            else:
                print("La opcion es incorrecta ingrese SI/NO")
                continue
            break
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entre 1 y 2 para el precio (puede ser decimal).")
print("=====================================")
print("Las habitaciones disponibles son:")
for i in rooms_check:
    print(i)
print("=====================================")
print(f"Hay {close_rooms} ocupadas y {open_rooms} disponibles")