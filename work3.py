weeks = int(input("Cuantas semans deseas registrar?: "))
points = 0
for i in range(weeks):
    days = int(input("Ingrese el numero de dias que ingreso en la semana: "))
    if days < 3:
        print("Usted obtiene 2 puntos")
        points += 2
    elif days >= 3 and days <=4:
        print("Usted obtiene 5 puntos")
        points += 5
    elif days >= 5:
        print("Usted obtiene 10 puntos")
        points += 10

print(f"Los puntos totales acumulados son {points}")
