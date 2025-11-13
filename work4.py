follow = True
genders = []
while follow:
    quantity = int(input("Cuantos generos deseas registrar: "))

    for i in range(quantity):
        gender = input("Ingresa el genero a registrar: ")

        if gender in genders:
            print("El genero que agregaste ya esta en tu lista de generos.")
            print(genders)
        else: 
            genders.append(gender)
            print(genders)