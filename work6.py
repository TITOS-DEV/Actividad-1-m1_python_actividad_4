
question = int(input("Cuantos vehiculos deseas registraar: "))
for i in range(question):
    name = input("Ingrese el modelo del vehiculo: ")
    hours_work = int(input("Cuantas horas de trabajo se usaron: "))
    tools = int(input("Cuantas piezas se cambiaron: "))

    value_hour = hours_work*20000
    value_tools = tools*50000

    total = value_hour+value_tools

    if hours_work > 10 or tools > 4:
        print(f"El vehiculo {name} tuvo un costo de {total:.2f} y el trabajo fue complejo")
    else:
        print(f"El vehiculo {name} tuvo un costo de {total:.2f} y el trabajo no fue complejo")