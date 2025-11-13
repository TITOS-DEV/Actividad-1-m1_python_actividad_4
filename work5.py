print("====BIENVENIDO AL REGISTRO DE NOTAS POR ESTUDIANTE====")
while True:
        try:
            question = int(input("Ingrese el numero de estudiantes: "))
            if question < 0 :
                print("El numero de estudiantes debe ser mayor a 0")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la cantidad de estudiantes.")
for i in range(question):
    name_student = input("Cual es el nombre del estudiante: ")
    while True:
        try:
            note = float(input("Ingrese la nota numero 1: "))
            if note < 0 or note > 5:
                print("La nota debe ser entre 0.0 y 5.0")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
    while True:
        try:
            note2 = float(input("Ingrese la nota numero 2: "))
            if note2 < 0 or note2 > 5:
                print("La nota debe ser entre 0.0 y 5.0")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
    while True:
        try:
            note3 = float(input("Ingrese la nota numero 3: "))
            if note3 < 0 or note3 > 5:
                print("La nota debe ser entre 0.0 y 5.0")
                continue
            break
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la nota (puede ser decimal).")
    
    average = (note+note2+note3)/3

    if average < 3:
        print("=======================================")
        print(f"El estudiante {name_student} es reprobado")
        print(f"La nota final es {average}")
        print("=======================================")
    else:
        print("=======================================")
        print(f"El estudiante {name_student} es aprobado")
        print(f"La nota final es {average}")
        print("=======================================")